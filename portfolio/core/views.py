from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Skill, Project, Certificate, Achievement, ContactMessage


def home(request):
    skills = Skill.objects.all()
    skill_groups = {}
    for skill in skills:
        cat = skill.get_category_display()
        skill_groups.setdefault(cat, []).append(skill)

    projects = Project.objects.all()
    certificates = Certificate.objects.all()
    achievements = Achievement.objects.all()

    context = {
        'skill_groups': skill_groups,
        'projects': projects,
        'certificates': certificates,
        'achievements': achievements,
    }
    return render(request, 'core/home.html', context)


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and message:
            ContactMessage.objects.create(name=name, email=email, message=message)
            messages.success(request, "Thanks for reaching out! I'll get back to you soon.")
        else:
            messages.error(request, "Please fill in all fields.")
        return redirect('home')
    return redirect('home')
