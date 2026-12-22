from django.db import models

class Faculty(models.Model):

    # Personal Details
    faculty_id = models.CharField(max_length=10, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    dob = models.DateField()

    mobile_no = models.CharField(max_length=10)
    alt_mobile_no = models.CharField(max_length=10, blank=True, null=True)

    mail = models.EmailField(unique=True)
    personal_mail = models.EmailField(blank=True, null=True)
    photo = models.FileField(upload_to='faculty_photos/', blank=True, null=True)

    blood_group = models.CharField(max_length=5)
    religion = models.CharField(max_length=30)
    community = models.CharField(max_length=30)
    nationality = models.CharField(max_length=30)
    marital_status = models.CharField(max_length=20)

    spouse_name = models.CharField(max_length=100, blank=True, null=True)

    aadhar_no = models.CharField(max_length=12, unique=True)

    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)

    # Address
    door_no = models.CharField(max_length=20)
    street = models.CharField(max_length=100)
    town_village = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)
    country = models.CharField(max_length=50)

    # Professional Details
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.faculty_id} - {self.first_name} {self.last_name}"