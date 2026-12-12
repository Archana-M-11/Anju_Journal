from django.contrib import admin
from .models import Goal, Entry, Task
admin.site.register([Goal, Entry, Task])
