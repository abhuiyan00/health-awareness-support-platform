from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("library/", views.library, name="library"),
    path("learn/<slug:slug>/", views.module_detail, name="module-detail"),
    path("learn/<slug:slug>/complete/", views.mark_complete, name="mark-complete"),
    path("check-ins/new/", views.check_in_create, name="check-in-create"),
    path("check-ins/", views.check_in_history, name="check-in-history"),
]

