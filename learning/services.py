from dataclasses import dataclass

from .models import CheckIn


@dataclass(frozen=True)
class EducationalPrompt:
    title: str
    body: str
    module_slug: str


def prompt_for(check_in: CheckIn | None) -> EducationalPrompt:
    """Return a deterministic learning prompt, never a diagnosis or treatment plan."""
    if check_in is None:
        return EducationalPrompt(
            "Start with a short check-in",
            "Notice your current energy, focus, and rest before choosing a learning topic.",
            "small-steps",
        )
    if check_in.sleep_quality <= 2:
        return EducationalPrompt(
            "Explore sleep foundations",
            "Review general sleep-hygiene information and consider a gentler learning plan today.",
            "sleep-foundations",
        )
    if check_in.energy <= 2 or check_in.focus <= 2:
        return EducationalPrompt(
            "Choose one small step",
            "A brief, specific action can be easier to start than an ambitious plan.",
            "small-steps",
        )
    return EducationalPrompt(
        "Build on today's capacity",
        "Your reflection suggests room for a focused learning session. Pick one module and pause when needed.",
        "sustainable-learning",
    )

