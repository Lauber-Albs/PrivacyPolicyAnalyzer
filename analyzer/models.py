from django.db import models

class PrivacyPolicy(models.Model):
    """A Model representing the privacy policy."""
    policy = models.TextField()

class Feedback(models.Model):
    """A Model representing the feedback form."""
    name = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)
    subject = models.CharField(max_length=300)
    feedback = models.TextField()