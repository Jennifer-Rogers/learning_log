from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Topic(models.Model):
    """ Topic for user to learn about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """Returns a readable string to represent the model."""
        return self.text

class Entry(models.Model):
    """Information learned about a topic."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

        def __str__(self):
            """Returns a readable string to represent the model."""
            return f"{self.text[:50]}..."
        