from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CheckInForm
from .models import CheckIn, LearningModule, Progress
from .services import prompt_for


def home(request: HttpRequest) -> HttpResponse:
    modules = LearningModule.objects.filter(is_published=True).order_by("order")[:3]
    return render(request, "learning/home.html", {"modules": modules})


@login_required
def dashboard(request: HttpRequest) -> HttpResponse:
    modules = LearningModule.objects.filter(is_published=True)
    completed = set(
        Progress.objects.filter(user=request.user).values_list("module_id", flat=True)
    )
    latest = CheckIn.objects.filter(user=request.user).first()
    return render(request, "learning/dashboard.html", {
        "modules": modules,
        "completed": completed,
        "latest": latest,
        "prompt": prompt_for(latest),
    })


@login_required
def library(request: HttpRequest) -> HttpResponse:
    modules = LearningModule.objects.filter(is_published=True).annotate(
        completions=Count("progress")
    )
    completed = set(
        Progress.objects.filter(user=request.user).values_list("module_id", flat=True)
    )
    return render(request, "learning/library.html", {
        "modules": modules,
        "completed": completed,
    })


@login_required
def module_detail(request: HttpRequest, slug: str) -> HttpResponse:
    module = get_object_or_404(LearningModule, slug=slug, is_published=True)
    is_complete = Progress.objects.filter(user=request.user, module=module).exists()
    return render(request, "learning/module_detail.html", {
        "module": module,
        "is_complete": is_complete,
    })


@login_required
@require_POST
def mark_complete(request: HttpRequest, slug: str) -> HttpResponse:
    module = get_object_or_404(LearningModule, slug=slug, is_published=True)
    _, created = Progress.objects.get_or_create(user=request.user, module=module)
    messages.success(request, "Module marked complete." if created else "Module was already complete.")
    return redirect("module-detail", slug=module.slug)


@login_required
def check_in_create(request: HttpRequest) -> HttpResponse:
    form = CheckInForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        check_in = form.save(commit=False)
        check_in.user = request.user
        check_in.save()
        messages.success(request, "Private check-in saved.")
        return redirect("dashboard")
    return render(request, "learning/check_in_form.html", {"form": form})


@login_required
def check_in_history(request: HttpRequest) -> HttpResponse:
    check_ins = CheckIn.objects.filter(user=request.user)[:30]
    return render(request, "learning/check_in_history.html", {"check_ins": check_ins})

