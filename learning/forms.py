from django import forms

from .models import CheckIn


class CheckInForm(forms.ModelForm):
    class Meta:
        model = CheckIn
        fields = ("energy", "focus", "sleep_quality", "note")
        widgets = {
            "energy": forms.RadioSelect(choices=[(i, str(i)) for i in range(1, 6)]),
            "focus": forms.RadioSelect(choices=[(i, str(i)) for i in range(1, 6)]),
            "sleep_quality": forms.RadioSelect(choices=[(i, str(i)) for i in range(1, 6)]),
            "note": forms.Textarea(attrs={"rows": 3, "maxlength": 280}),
        }
        help_texts = {
            "energy": "1 means very low; 5 means very high.",
            "focus": "A personal reflection, not a clinical assessment.",
            "sleep_quality": "How rested you feel, not a medical measure.",
            "note": "Optional. Avoid names, diagnoses, or other sensitive details.",
        }

