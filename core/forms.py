from django import forms
from .models import ContactSubmission


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactSubmission
        fields = ['name', 'email', 'intent', 'message']
        widgets = {
            'name':    forms.TextInput(attrs={'placeholder': 'Your name'}),
            'email':   forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'intent':  forms.Select(),
            'message': forms.Textarea(attrs={'placeholder': 'What are you working on?', 'rows': 5}),
        }
