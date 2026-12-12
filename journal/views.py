import random
from datetime import date
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import EntryForm, GoalForm
from .models import Goal, Entry, Task
from .quotes import ALL, CHAPTERS, REMINDERS
from django.conf import settings

def page(request, template, **ctx):
    ctx["quotes"] = random.sample(ALL, 3)
    return render(request, template, ctx)

@login_required
def home(request):
    today = timezone.localdate()
    text = request.POST.get("text", "").strip()
    if request.method == "POST" and text:
        Task.objects.create(text=text[:150])
        return redirect("home")
    return page(request, "home.html", tasks=Task.objects.filter(day=today),
                days=max((date(2027, 1, 1) - today).days, 0),
                dreams=Goal.objects.order_by("id"))

@login_required
@require_POST
def toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.done = not task.done
    task.save()
    return redirect("home")

@login_required
def read(request):
    return page(request, "read.html", big=random.choice(ALL), reminders=REMINDERS)

@login_required
def chapters(request):
    return page(request, "chapters.html", chapters=CHAPTERS)

@login_required
def goals(request):
    form = GoalForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect("goals")
    items = Goal.objects.all().order_by("id")
    counts = [(label, items.filter(status=key).count()) for key, label in Goal.STATUS]
    return page(request, "goals.html", goals=items, form=form, counts=counts, statuses=Goal.STATUS)

@login_required
@require_POST
def status(request, pk):
    goal = get_object_or_404(Goal, pk=pk)
    new = request.POST.get("status")
    if new in dict(Goal.STATUS):
        goal.status = new
        goal.achieved_on = timezone.localdate() if new == "done" else None
        goal.save()
    return redirect("goals")

TITLES = {"diary": "My diary", "win": "Little wins", "letter": "Letters to myself"}

@login_required
def entries(request, kind):
    if kind not in TITLES:
        raise Http404
    form = EntryForm(request.POST or None, request.FILES or None)
    if kind != "letter":
        del form.fields["open_on"]
    if form.is_valid():
        entry = form.save(commit=False)
        entry.kind = kind
        entry.save()
        return redirect("entries", kind)
    return page(request, "entries.html", title=TITLES[kind], form=form,
                entries=Entry.objects.filter(kind=kind))

@login_required
def archive(request):
    return page(request, "archive.html", entries=Entry.objects.all(),
                done=Goal.objects.filter(status="done").order_by("-achieved_on"))

@login_required
def photo(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    if not entry.photo or entry.sealed:
        raise Http404
    return FileResponse(entry.photo.open("rb"))

@login_required
def pic(request, name):
    path = settings.BASE_DIR / "journal" / "pics" / f"{name}.jpg"
    if not path.exists():
        raise Http404
    return FileResponse(path.open("rb"))

@login_required
@require_POST
def goal_edit(request, pk):
    goal = get_object_or_404(Goal, pk=pk)
    if "delete" in request.POST:
        goal.delete()
    else:
        form = GoalForm(request.POST, request.FILES, instance=goal)
        if form.is_valid():
            form.save()
    return redirect("goals")

@login_required
def goal_photo(request, pk):
    goal = get_object_or_404(Goal, pk=pk)
    if not goal.photo:
        raise Http404
    return FileResponse(goal.photo.open("rb"))

@login_required
@require_POST
def delete(request, what, pk):
    model = {"task": Task, "entry": Entry, "dream": Goal}.get(what)
    if not model:
        raise Http404
    item = get_object_or_404(model, pk=pk)
    photo = getattr(item, "photo", None)
    if photo:
        photo.delete(save=False)
    item.delete()
    back = {"task": "home", "dream": "goals"}
    if what == "entry":
        return redirect("entries", item.kind)
    return redirect(back[what])
