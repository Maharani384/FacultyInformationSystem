from django.db import models


class Faculty(models.Model):

    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    dob = models.DateField()

    mobile = models.CharField(max_length=15)
    alternate_mobile = models.CharField(max_length=15, blank=True)

    official_email = models.EmailField(unique=True)
    personal_email = models.EmailField(blank=True)

    photo = models.ImageField(
        upload_to="faculty_photos/",
        blank=True,
        null=True
    )

    blood_group = models.CharField(max_length=10)
    religion = models.CharField(max_length=50)
    community = models.CharField(max_length=50)
    nationality = models.CharField(max_length=50)

    marital_status = models.CharField(max_length=20)
    spouse_name = models.CharField(max_length=100, blank=True)

    # Family Information
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)

    # Identity Information
    aadhaar_number = models.CharField(max_length=12, unique=True)

    # Address Information
    door_no = models.CharField(max_length=30)
    street = models.CharField(max_length=150)
    town = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    country = models.CharField(max_length=100, default="India")

    # Professional Information
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Qualification(models.Model):

    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE
    )

    qualification = models.CharField(max_length=100)
    board_university = models.CharField(max_length=200)
    year_of_completion = models.IntegerField()
    grade_percentage = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.faculty.first_name} - {self.qualification}"


class Experience(models.Model):

    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE
    )

    institution = models.CharField(max_length=200)

    designation = models.CharField(max_length=100)

    from_date = models.DateField()

    to_date = models.DateField()

    last_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.faculty} - {self.designation}"