from django.db import models


class Evaluation(models.Model):
    title = models.CharField(max_length=255, unique=True)
    score = models.PositiveIntegerField()
    feedback = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['title']

