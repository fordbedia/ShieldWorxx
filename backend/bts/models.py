from django.db import models

# Create your models here.
class BtsHeadline(models.Model):
    headline = models.TextField()
    tagline = models.TextField(default='')
    content = models.TextField()
    fb_link = models.URLField()
    yt_link = models.URLField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

class BtsPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    excerpt = models.TextField()
    yt_link = models.URLField()
    fb_link = models.URLField()
    slug = models.SlugField()
    image_url = models.URLField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
