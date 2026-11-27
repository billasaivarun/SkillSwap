from django import forms
from .models import Skill, Profile, SkillWanted, Message, Session, Review, Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['title', 'category', 'description', 'level', 'duration', 'mode', 'wants', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'wants': forms.TextInput(attrs={'placeholder': 'e.g., Web Development, Photography'}),
            'duration': forms.TextInput(attrs={'placeholder': 'e.g., 1 hour, 30 mins'}),
        }

class SkillWantedForm(forms.ModelForm):
    class Meta:
        model = SkillWanted
        fields = ['title', 'category', 'description', 'level_needed']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'location', 'availability', 'profile_picture']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'availability': forms.Textarea(attrs={'rows': 3, 'placeholder': 'e.g., Weekdays 6-9 PM, Weekends flexible'}),
        }

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email address is already registered.")
        return email

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Type your message...'}),
        }

class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['scheduled_date', 'duration', 'meeting_link', 'notes']
        widgets = {
            'scheduled_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, f'{i}★') for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4}),
        }
