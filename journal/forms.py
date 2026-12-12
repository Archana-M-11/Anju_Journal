from django import forms
from .models import Entry, Goal

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ["text", "photo", "open_on"]
        labels = {"text": "Write here", "photo": "Add a photo"}
        widgets = {"open_on": forms.DateInput(attrs={"type": "date"})}

class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ["title", "note", "photo"]
        labels = {"title": "New dream", "note": "First tiny step", "photo": "Picture for this dream"}
