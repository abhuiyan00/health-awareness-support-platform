from django.contrib import admin

from .models import CheckIn, LearningModule, Progress


@admin.register(LearningModule)
class LearningModuleAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_published", "source_label")
    list_filter = ("is_published",)
    prepopulated_fields = {"slug": ("title",)}


@admin.register(CheckIn)
class CheckInAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "created_at")
    list_select_related = ("user",)


@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "module", "completed_at")
    list_select_related = ("user", "module")

