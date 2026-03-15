from django import forms

class SymptomForm(forms.Form):
    symptoms = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Enter your symptoms or health concerns...',
            'rows': 4,
            'class': 'form-control'
        }),
        label="Symptom Details"
    )
