from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="タイトル")
    content = models.TextField(verbose_name="本文")
    image = models.ImageField(upload_to='images/', blank=True, null=True, verbose_name="画像")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="投稿日時")

    def __str__(self):
        return self.title