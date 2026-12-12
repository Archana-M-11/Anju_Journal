from django.db import models
from django.utils import timezone

class Goal(models.Model):
    STATUS = [("todo", "Still to do"), ("doing", "Achieving"), ("done", "Achieved")]
    title = models.CharField(max_length=120)
    note = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=5, choices=STATUS, default="todo")
    photo = models.ImageField(upload_to="dreams/", blank=True)
    pic = models.CharField(max_length=40, blank=True)
    achieved_on = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.title

class Entry(models.Model):
    KINDS = [("diary", "Diary"), ("win", "Little win"), ("letter", "Letter")]
    kind = models.CharField(max_length=6, choices=KINDS)
    text = models.TextField()
    photo = models.ImageField(upload_to="photos/", blank=True)
    open_on = models.DateField("Open on", null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created"]
    @property
    def sealed(self):
        return bool(self.open_on and self.open_on > timezone.localdate())

class Task(models.Model):
    day = models.DateField(default=timezone.localdate)
    text = models.CharField(max_length=150)
    done = models.BooleanField(default=False)
