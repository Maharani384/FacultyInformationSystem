from django import forms
from .models import Faculty, Qualification, Experience


class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = "__all__"

        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "gender": forms.TextInput(attrs={"class": "form-control"}),
            "dob": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "mobile": forms.TextInput(attrs={"class": "form-control"}),
            "alternate_mobile": forms.TextInput(attrs={"class": "form-control"}),
            "official_email": forms.EmailInput(attrs={"class": "form-control"}),
            "personal_email": forms.EmailInput(attrs={"class": "form-control"}),
            "photo": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "blood_group": forms.TextInput(attrs={"class": "form-control"}),
            "religion": forms.TextInput(attrs={"class": "form-control"}),
            "community": forms.TextInput(attrs={"class": "form-control"}),
            "nationality": forms.TextInput(attrs={"class": "form-control"}),
            "marital_status": forms.TextInput(attrs={"class": "form-control"}),
            "spouse_name": forms.TextInput(attrs={"class": "form-control"}),
            "father_name": forms.TextInput(attrs={"class": "form-control"}),
            "mother_name": forms.TextInput(attrs={"class": "form-control"}),
            "aadhaar_number": forms.TextInput(attrs={"class": "form-control"}),
            "door_no": forms.TextInput(attrs={"class": "form-control"}),
            "street": forms.TextInput(attrs={"class": "form-control"}),
            "town": forms.TextInput(attrs={"class": "form-control"}),
            "district": forms.TextInput(attrs={"class": "form-control"}),
            "pincode": forms.TextInput(attrs={"class": "form-control"}),
            "country": forms.TextInput(attrs={"class": "form-control"}),
            "department": forms.TextInput(attrs={"class": "form-control"}),
            "designation": forms.TextInput(attrs={"class": "form-control"}),
        }


class QualificationForm(forms.ModelForm):
    class Meta:
        model = Qualification
        fields = "__all__"

        widgets = {
            "faculty": forms.Select(attrs={"class": "form-select"}),
            "qualification": forms.TextInput(attrs={"class": "form-control"}),
            "board_university": forms.TextInput(attrs={"class": "form-control"}),
            "year_of_completion": forms.NumberInput(attrs={"class": "form-control"}),
            "grade_percentage": forms.TextInput(attrs={"class": "form-control"}),
        }


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = "__all__"

        widgets = {
            "faculty": forms.Select(attrs={"class": "form-select"}),
            "institution": forms.TextInput(attrs={"class": "form-control"}),
            "designation": forms.TextInput(attrs={"class": "form-control"}),
            "from_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "to_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "last_salary": forms.NumberInput(attrs={"class": "form-control"}),
        }