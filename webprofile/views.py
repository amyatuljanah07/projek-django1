from django.shortcuts import render, redirect
from .models import myproject, guestbook


def home(request):
    return render(request, 'home.html')  # Gunakan ini untuk homepage utama

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def my_project_view(request):
    project = myproject.objects.all()
    return render(request, 'myproject.html', {'project': project})

def guestbook(request):
    return redirect('guestbook')  # Redirect ke halaman guestbook setelah submit
    