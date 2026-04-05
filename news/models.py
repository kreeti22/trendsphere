from django.db import models

# Create your models here.

class Article(models.Model):
    title = models.CharField(max_length=500)
    summary = models.TextField()
    url = models.URLField()
    image_url = models.URLField(blank=True)
    source = models.CharField(max_length=200)
    topic = models.CharField(max_length=100)
    published_at = models.DateTimeField()

    def __str__(self):
        return self.title