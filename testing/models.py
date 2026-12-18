from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.

User = get_user_model()


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    full_name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username
    
    
class Course(models.Model):
    user = models.ManyToManyField(StudentProfile, related_name="courses")
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name


    