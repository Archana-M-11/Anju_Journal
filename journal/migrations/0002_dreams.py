from django.db import migrations
DREAMS = [("social", "Grow on Instagram", "Post one reel without overthinking"),
    ("youtube", "Earn a YouTube play button", "Record the first video"),
    ("", "Shine on stage", "Say yes to one stage"),
    ("", "Win an award", "Enter one competition"),
    ("calm", "Be a peaceful, confident woman", "Ten quiet minutes a day")]
def seed(apps, schema_editor):
    Goal = apps.get_model("journal", "Goal")
    for pic, title, note in DREAMS:
        Goal.objects.create(pic=pic, title=title, note=note)
class Migration(migrations.Migration):
    dependencies = [("journal", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
