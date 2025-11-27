from django.db import models
import uuid


class EmojiStory(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    emoji_sequence = models.TextField()
    translation = models.TextField()
    author_nickname = models.CharField(max_length=255)
    likes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'emoji_stories'
        ordering = ['-created_at']

    def __str__(self):
        return f"EmojiStory(id='{self.id}', author='{self.author_nickname}')"


class Translation(models.Model):
    id = models.AutoField(primary_key=True)
    story_id = models.CharField(max_length=36)
    translation = models.TextField()
    votes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'translations'

    def __str__(self):
        return f"Translation(id={self.id}, story_id='{self.story_id}')"
