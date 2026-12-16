from pathlib import Path
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import StudentRegistrationForm, ProjectForm, ReviewForm
from .models import Project


def home(request):
    return render(request, 'home.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('teacher_dashboard' if request.user.is_staff else 'student_dashboard')
    form = StudentRegistrationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()  # Django hashes the password; new users are not staff.
        messages.success(request, 'Account created. Please log in.')
        return redirect('student_login')
    return render(request, 'form.html', {'form': form, 'heading': 'Student registration'})


def role_login(request, teacher=False):
    if request.user.is_authenticated:
        return redirect('teacher_dashboard' if request.user.is_staff else 'student_dashboard')
    form = AuthenticationForm(request, data=request.POST if request.method == 'POST' else None)
    if not teacher:
        form.fields['username'].label = 'Roll number'
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        if user.is_staff == teacher:
            login(request, user)
            return redirect('teacher_dashboard' if teacher else 'student_dashboard')
        form.add_error(None, 'Please use the correct login page for your role.')
    return render(request, 'form.html', {'form': form, 'heading': 'Teacher login' if teacher else 'Student login'})


@require_POST
@login_required
def sign_out(request):
    logout(request)
    return redirect('home')


@login_required
def student_dashboard(request):
    if request.user.is_staff:
        return redirect('teacher_dashboard')
    projects = Project.objects.filter(student=request.user).order_by('-submitted_at')
    return render(request, 'student_dashboard.html', {'projects': projects})


@login_required
def submit_project(request):
    if request.user.is_staff:
        raise PermissionDenied
    form = ProjectForm(request.POST if request.method == 'POST' else None,
                       request.FILES if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        project = form.save(commit=False)
        project.student = request.user
        project.save()
        messages.success(request, 'Project submitted successfully.')
        return redirect('student_dashboard')
    return render(request, 'form.html', {'form': form, 'heading': 'Submit project'})


@login_required(login_url='teacher_login')
def teacher_dashboard(request):
    if not request.user.is_staff:
        raise PermissionDenied
    projects = Project.objects.select_related('student').order_by('student__username', '-submitted_at')
    return render(request, 'teacher_dashboard.html', {'projects': projects})


@login_required(login_url='teacher_login')
def review_project(request, pk):
    if not request.user.is_staff:
        raise PermissionDenied
    project = get_object_or_404(Project, pk=pk)
    form = ReviewForm(request.POST if request.method == 'POST' else None, instance=project)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Review status updated.')
        return redirect('teacher_dashboard')
    return render(request, 'review.html', {'form': form, 'project': project})


@login_required
def download_ppt(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if not request.user.is_staff and project.student_id != request.user.id:
        raise PermissionDenied
    try:
        file = project.presentation.open('rb')
    except FileNotFoundError:
        raise Http404('Presentation not found.')
    return FileResponse(file, as_attachment=True, filename=Path(project.presentation.name).name)
