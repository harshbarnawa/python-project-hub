from urllib.parse import urlsplit
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Project


class StudentRegistrationForm(UserCreationForm):
    first_name = forms.CharField(label='Full name', max_length=150)

    class Meta:
        model = User
        fields = ['first_name', 'username', 'password1', 'password2']
        labels = {'username': 'Roll number'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Roll number'


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'github_url', 'presentation']
        labels = {'title': 'Project title', 'github_url': 'GitHub repository URL',
                  'presentation': 'Project PPT (.ppt or .pptx)'}
        widgets = {'presentation': forms.ClearableFileInput(attrs={'accept': '.ppt,.pptx'})}

    def clean_github_url(self):
        value = self.cleaned_data['github_url']
        url = urlsplit(value)
        parts = [p for p in url.path.split('/') if p]
        if url.scheme != 'https' or url.netloc.lower() != 'github.com' or len(parts) != 2:
            raise forms.ValidationError('Enter a GitHub repository URL, e.g. https://github.com/user/repo.')
        return value

    def clean_presentation(self):
        file = self.cleaned_data['presentation']
        if file.size > 20 * 1024 * 1024:
            raise forms.ValidationError('Maximum file size is 20 MB.')
        return file


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['status']
