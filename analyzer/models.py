from django.db import models

class PrivacyPolicy(models.Model):
    """A Model representing the privacy policy."""
    policy = models.CharField(max_length=1000000000)
