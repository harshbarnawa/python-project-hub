from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator


class Project(models.Model):
    STATUS_CHOICES = [
        ('unchecked', 'Unchecked'),
        ('checked', 'Checked'),
        ('incomplete', 'Incomplete'),
    ]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    github_url = models.URLField(max_length=500)
    presentation = models.FileField(
        upload_to='presentations/',
        validators=[FileExtensionValidator(['ppt', 'pptx'])],
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='unchecked')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
