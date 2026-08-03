from django.contrib import messages
from django.shortcuts import render

from .forms import ContactForm
from .models import Skill, Experience, Project


def home(request):
    return render(request, "portfolio/home.html")


def about(request):

    skills = Skill.objects.all()
    experiences = Experience.objects.all()

    context = {
        "skills": skills,
        "experiences": experiences,
    }

    return render(request, "portfolio/about.html", context)


def projects(request):

    projects = Project.objects.all()

    return render(
        request,
        "portfolio/projects.html",
        {"projects": projects}
    )


def contact(request):

    form = ContactForm()

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():

            messages.success(
                request,
                "Thank you! Your message has been received."
            )

            form = ContactForm()

    return render(
        request,
        "portfolio/contact.html",
        {"form": form}
    )