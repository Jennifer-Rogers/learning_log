from urllib import request

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def register(request):
    """New user registration form."""
    if request.method != 'POST':
        # Show a blank registration form.
        form = UserCreationForm()
    else:
        # Handle submitted form.
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log user in and sends to home page.
            login(request, new_user)
            return redirect('learning_logs:index')

    # Show an empty form.
    context = {'form': form}
    return render(request, 'registration/register.html', context)