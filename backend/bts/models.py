from attr.validators import max_len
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
    title = models.CharField(max_length=2048)
    content = models.TextField()
    excerpt = models.TextField()
    yt_link = models.URLField(max_length=2048)
    fb_link = models.URLField(max_length=2048)
    slug = models.SlugField()
    image_url = models.URLField(max_length=2048)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
