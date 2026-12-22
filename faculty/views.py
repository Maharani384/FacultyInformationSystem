from django.shortcuts import render, redirect, get_object_or_404

from .models import Faculty, Qualification, Experience
from .forms import FacultyForm, QualificationForm, ExperienceForm


# -------------------------
# Dashboard
# -------------------------

def faculty_dashboard(request):

    total_faculty = Faculty.objects.count()

    return render(
        request,
        "faculty/faculty_dashboard.html",
        {
            "total_faculty": total_faculty
        }
    )


# -------------------------
# Faculty
# -------------------------

def add_faculty(request):

    if request.method == "POST":

        form = FacultyForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect("faculty_list")

    else:

        form = FacultyForm()

    return render(
        request,
        "faculty/add_faculty.html",
        {
            "form": form
        }
    )


def faculty_list(request):

    faculties = Faculty.objects.all()

    return render(
        request,
        "faculty/faculty_list.html",
        {
            "faculties": faculties
        }
    )


def edit_faculty(request, id):

    faculty = get_object_or_404(
        Faculty,
        id=id
    )

    if request.method == "POST":

        form = FacultyForm(
            request.POST,
            request.FILES,
            instance=faculty
        )

        if form.is_valid():

            form.save()

            return redirect("faculty_list")

    else:

        form = FacultyForm(
            instance=faculty
        )

    return render(
        request,
        "faculty/add_faculty.html",
        {
            "form": form
        }
    )


def delete_faculty(request, id):

    faculty = get_object_or_404(
        Faculty,
        id=id
    )

    if request.method == "POST":

        faculty.delete()

        return redirect("faculty_list")

    return render(
        request,
        "faculty/delete_faculty.html",
        {
            "faculty": faculty
        }
    )


# -------------------------
# Qualification
# -------------------------

def add_qualification(request):

    if request.method == "POST":

        form = QualificationForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect("qualification_list")

        else:

            print(form.errors)

    else:

        form = QualificationForm()

    return render(
        request,
        "faculty/qualification_add.html",
        {
            "form": form
        }
    )


def qualification_list(request):

    qualifications = Qualification.objects.all()

    return render(
        request,
        "faculty/qualification_list.html",
        {
            "qualifications": qualifications
        }
    )


# -------------------------
# Experience
# -------------------------

def add_experience(request):

    if request.method == "POST":

        form = ExperienceForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect("experience_list")

        else:

            print(form.errors)

    else:

        form = ExperienceForm()

    return render(
        request,
        "faculty/experience_add.html",
        {
            "form": form
        }
    )


def experience_list(request):

    experiences = Experience.objects.all()

    return render(
        request,
        "faculty/experience_list.html",
        {
            "experiences": experiences
        }
    )