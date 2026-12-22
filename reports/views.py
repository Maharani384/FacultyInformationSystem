from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from faculty.models import Faculty, Qualification, Experience

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
    Image,
)
from reportlab.lib.units import inch
from io import BytesIO
import os

from django.conf import settings


def reports_dashboard(request):
    return render(request, "reports/reports_dashboard.html")


def generate_report(request):

    faculty_list = Faculty.objects.all()

    if request.method == "POST":

        faculty_id = request.POST.get("faculty")

        faculty = get_object_or_404(Faculty, id=faculty_id)

        qualifications = Qualification.objects.filter(
            faculty=faculty
        )

        experiences = Experience.objects.filter(
            faculty=faculty
        )

        context = {
            "faculty": faculty,
            "qualifications": qualifications,
            "experiences": experiences,
        }

        return render(
            request,
            "reports/faculty_report.html",
            context,
        )

    return render(
        request,
        "reports/generate_report.html",
        {
            "faculty_list": faculty_list
        },
    )
def download_report(request, faculty_id):

    faculty = get_object_or_404(Faculty, id=faculty_id)
    qualifications = Qualification.objects.filter(faculty=faculty)
    experiences = Experience.objects.filter(faculty=faculty)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'attachment; filename="{faculty.first_name}_Profile.pdf"'
    )

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    # ===========================
    # TITLE
    # ===========================

    title = Paragraph(
        "<b><font size=18>FACULTY PROFILE</font></b>",
        styles["Title"],
    )

    elements.append(title)
    elements.append(Spacer(1, 20))

    # ===========================
    # PHOTO
    # ===========================

    if faculty.photo:

        image_path = os.path.join(
            settings.MEDIA_ROOT,
            str(faculty.photo)
        )

        if os.path.exists(image_path):

            img = Image(
                image_path,
                width=1.3 * inch,
                height=1.5 * inch,
            )

            elements.append(img)
            elements.append(Spacer(1, 15))

    # ===========================
    # PERSONAL INFORMATION
    # ===========================

    heading = Paragraph(
        "<b>PERSONAL INFORMATION</b>",
        styles["Heading2"],
    )

    elements.append(heading)
    elements.append(Spacer(1, 10))

    personal_data = [

        ["Name", f"{faculty.first_name} {faculty.last_name}"],

        ["Gender", faculty.gender],

        ["Date of Birth", str(faculty.dob)],

        ["Mobile", faculty.mobile],

        ["Alternate Mobile", faculty.alternate_mobile],

        ["Official Email", faculty.official_email],

        ["Personal Email", faculty.personal_email],

        ["Blood Group", faculty.blood_group],

        ["Religion", faculty.religion],

        ["Community", faculty.community],

        ["Nationality", faculty.nationality],

        ["Marital Status", faculty.marital_status],

        ["Spouse Name", faculty.spouse_name],

        ["Father Name", faculty.father_name],

        ["Mother Name", faculty.mother_name],

        ["Aadhaar Number", faculty.aadhaar_number],

        ["Door No", faculty.door_no],

        ["Street", faculty.street],

        ["Town", faculty.town],

        ["District", faculty.district],

        ["Pincode", faculty.pincode],

        ["Country", faculty.country],

        ["Department", faculty.department],

        ["Designation", faculty.designation],
    ]

    table = Table(
        personal_data,
        colWidths=[170, 300],
    )

    table.setStyle(
        TableStyle(
            [

                ("GRID", (0, 0), (-1, -1), 1, colors.black),

                ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),

                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),

            ]
        )
    )

    elements.append(table)
    elements.append(Spacer(1, 20))
    # ===========================
    # QUALIFICATION
    # ===========================

    elements.append(
        Paragraph("<b>QUALIFICATION</b>", styles["Heading2"])
    )

    elements.append(Spacer(1, 10))

    qualification_data = [
        [
            "S.No",
            "Qualification",
            "University",
            "Year",
            "Grade"
        ]
    ]

    for i, q in enumerate(qualifications, start=1):

        qualification_data.append(
            [
                str(i),
                q.qualification,
                q.board_university,
                str(q.year_of_completion),
                q.grade_percentage,
            ]
        )

    qualification_table = Table(
        qualification_data,
        colWidths=[40, 120, 170, 60, 70]
    )

    qualification_table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )

    elements.append(qualification_table)

    elements.append(Spacer(1, 20))

    # ===========================
    # EXPERIENCE
    # ===========================

    elements.append(
        Paragraph("<b>EXPERIENCE</b>", styles["Heading2"])
    )

    elements.append(Spacer(1, 10))

    experience_data = [
        [
            "S.No",
            "Institution",
            "Designation",
            "From",
            "To",
            "Salary",
        ]
    ]

    for i, e in enumerate(experiences, start=1):

        experience_data.append(
            [
                str(i),
                e.institution,
                e.designation,
                str(e.from_date),
                str(e.to_date),
                str(e.last_salary),
            ]
        )

    experience_table = Table(
        experience_data,
        colWidths=[35, 120, 110, 60, 60, 65]
    )

    experience_table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgreen),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )

    elements.append(experience_table)

    pdf.build(elements)

    return response