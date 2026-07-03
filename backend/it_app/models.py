from django.db import models
# Create your models here.

class JobSeekerApplication(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    place = models.CharField(max_length=200)
    applicant_type = models.CharField(max_length=50, default="Job Seeker")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name

class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="services/")

    def __str__(self):
        return self.title


class Products(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.title

class Events(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="events/")

    def __str__(self):
        return self.title

class Blog(models.Model):
    category = models.CharField(max_length=100)
    date = models.DateField()
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
        
class Career(models.Model):

    WORK_MODE_CHOICES = (
        ("Remote", "Remote"),
        ("Hybrid", "Hybrid"),
        ("Onsite", "Onsite"),
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    work_mode = models.CharField(
        max_length=20,
        choices=WORK_MODE_CHOICES
    )

    last_date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title


class CareerApplication(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    resume = models.FileField(
        upload_to="resumes/"
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.full_name