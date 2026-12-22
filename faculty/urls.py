from django.urls import path
from . import views

urlpatterns = [

    # Dashboard
    path(
        '',
        views.faculty_dashboard,
        name='faculty_dashboard'
    ),

    # Add Faculty
    path(
        'add/',
        views.add_faculty,
        name='add_faculty'
    ),

    # Faculty List
    path(
        'list/',
        views.faculty_list,
        name='faculty_list'
    ),

    # Edit Faculty
    path(
        'edit/<int:id>/',
        views.edit_faculty,
        name='edit_faculty'
    ),

    # Delete Faculty
    path(
        'delete/<int:id>/',
        views.delete_faculty,
        name='delete_faculty'
    ),
# Qualification
path(
    "qualification/add/",
    views.add_qualification,
    name="add_qualification"
),

path(
    "qualification/list/",
    views.qualification_list,
    name="qualification_list"
),

# Experience
path(
    "experience/add/",
    views.add_experience,
    name="add_experience"
),

path(
    "experience/list/",
    views.experience_list,
    name="experience_list"
),

]