from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views as v
urlpatterns = [
    path("", v.home, name="home"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(next_page="login"), name="logout"),
    path("read/", v.read, name="read"),
    path("chapters/", v.chapters, name="chapters"),
    path("goals/", v.goals, name="goals"),
    path("goals/<int:pk>/", v.status, name="status"),
    path("goals/<int:pk>/edit/", v.goal_edit, name="goal_edit"),
    path("goals/<int:pk>/photo/", v.goal_photo, name="goal_photo"),
    path("delete/<slug:what>/<int:pk>/", v.delete, name="delete"),
    path("task/<int:pk>/", v.toggle, name="toggle"),
    path("write/<slug:kind>/", v.entries, name="entries"),
    path("archive/", v.archive, name="archive"),
    path("photo/<int:pk>/", v.photo, name="photo"),
    path("pic/<slug:name>/", v.pic, name="pic"),
]
