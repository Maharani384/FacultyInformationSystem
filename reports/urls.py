from django.urls import path
from . import views

urlpatterns = [
    path("", views.reports_dashboard, name="reports_dashboard"),

    path(
        "generate/",
        views.generate_report,
        name="generate_report"
    ),

    path(
        "download/<int:faculty_id>/",
        views.download_report,
        name="download_report"
    ),
]