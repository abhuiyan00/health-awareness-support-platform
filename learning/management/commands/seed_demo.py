import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from learning.models import LearningModule


MODULES = [
    {
        "slug": "small-steps",
        "title": "Small steps and sustainable goals",
        "summary": "Turn a broad intention into one specific, realistic next action.",
        "body": (
            "A small action reduces the friction of starting. Choose something observable, "
            "bounded, and kind to your future self. Review what happened without treating a "
            "missed step as a character judgement."
        ),
        "source_label": "WHO — Doing What Matters in Times of Stress",
        "source_url": "https://www.who.int/publications/i/item/9789240003927",
        "order": 10,
    },
    {
        "slug": "sleep-foundations",
        "title": "Sleep foundations",
        "summary": "General educational habits that can support a consistent sleep routine.",
        "body": (
            "Keep wake and sleep times reasonably consistent, make time to wind down, and "
            "notice environmental factors such as light and noise. Persistent sleep problems "
            "deserve discussion with a qualified health professional."
        ),
        "source_label": "NHS — How to get to sleep",
        "source_url": "https://www.nhs.uk/live-well/sleep-and-tiredness/how-to-get-to-sleep/",
        "order": 20,
    },
    {
        "slug": "sustainable-learning",
        "title": "Sustainable learning",
        "summary": "Use focused sessions, retrieval, and recovery instead of endless cramming.",
        "body": (
            "Choose one objective, remove avoidable distractions, then test what you can "
            "recall. Space later reviews instead of repeating everything at once, and include "
            "breaks in the plan."
        ),
        "source_label": "The Learning Scientists — retrieval practice",
        "source_url": "https://www.learningscientists.org/blog/2016/6/23-1",
        "order": 30,
    },
]


class Command(BaseCommand):
    help = "Create deterministic educational content and an optional local demo user."

    def handle(self, *args, **options):
        for item in MODULES:
            LearningModule.objects.update_or_create(
                slug=item["slug"], defaults={**item, "is_published": True}
            )

        password = os.getenv("DEMO_PASSWORD")
        if password:
            user_model = get_user_model()
            user, _ = user_model.objects.get_or_create(username="demo")
            user.set_password(password)
            user.save(update_fields=["password"])
            self.stdout.write("Updated local demo user from DEMO_PASSWORD.")
        else:
            self.stdout.write("Seeded modules. Set DEMO_PASSWORD to create/update a local demo login.")

