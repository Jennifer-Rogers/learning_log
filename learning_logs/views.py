from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404

from .models import Topic, Entry
from .forms import TopicForm, EntryForm

def index(request):
    """Learning Logs home page."""
    return render(request, 'learning_logs/index.html')

@login_required
def topics(request):
    """All topics"""
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = { 'topics': topics }
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """Single Topic and it's entries."""
    topic = Topic.objects.get(id=topic_id)
    # Ensure the topic belongs to the correct user.
    if topic.owner != request.user:
        raise Http404

    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """ Create a new topic."""
    if request.method != 'POST':
        # Show an empty fomr..
        form = TopicForm()
    else:
        # Handle information entered.
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    # Send form back to page.
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    # create a new entry for a specific topic.
    topic = Topic.objects.get(id=topic_id)
    if request.method != 'POST':
        # Show an empty form.
        form = EntryForm()
    else:
        # Handle information entered.
        form = EntryForm(data=request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.topic = topic
            entry.save()
            return redirect('learning_logs:topic', topic_id=topic.id)

    # Send form back to page.
    context = {'form': form, 'topic': topic}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """Fix an existing entry."""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic
    if topic.owner != request.user:
        raise Http404

    if request.method != 'POST':
        # Show an empty form.
        form = EntryForm(instance=entry)
    else:
        # Handle information entered.
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)

    # Send form back to page.
    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)
