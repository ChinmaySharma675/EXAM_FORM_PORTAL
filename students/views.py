from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ExamFormForm


def home_redirect(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


@login_required
def dashboard(request):
    return render(request, 'students/dashboard.html', {
        'user': request.user
    })


@login_required
def fill_exam_form(request):
    if request.method == 'POST':
        form = ExamFormForm(request.POST)
        if form.is_valid():
            exam_form = form.save(commit=False)
            exam_form.user = request.user
            exam_form.save()
            messages.success(request, 'Your exam form has been submitted successfully!')
            return redirect('success')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ExamFormForm()

    return render(request, 'students/exam_form.html', {'form': form})


@login_required
def success(request):
    return render(request, 'students/success.html')
