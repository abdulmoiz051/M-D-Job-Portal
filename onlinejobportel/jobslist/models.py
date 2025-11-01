from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.conf import settings
from .utils import slug_create
# Create your models here.

class custom_user(AbstractUser):
    Profile = models.ImageField(upload_to='profile/',null=True,blank=True)
    email = models.EmailField(unique=True)
    Skills = models.TextField()
    Education = models.CharField(max_length=50)
    Phone_number = PhoneNumberField(region='PK')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

class Job_Post_Card(models.Model):
    choice_career = [
        ('Intern/Student','Intern/Student'),
        ('Entry Level','Entry Level'),
        ('Experienced Professional','Experienced Professional'),
        ('Department Head','Department Head'),
    ]
    choice_salary = [
        ('10000-20000','10000-20000'),
        ('30000-40000','30000-40000'),
        ('50000-60000','50000-60000'),
        ('70000-80000','70000-80000'),
        ('90000-100000','90000-100000'),
        ('100000++','100000++'),
    ]
    choice_gender = [
        ('Male','Male'),
        ('female','female'),
        ('No Preference','No Preference'),
    ]
    choice_timings = [
        ('Full-time','Full-time'),
        ('Part-time','Part-time'),
    ]
    choice_sides = [
        ('Remote','Remote'),
        ('On-site','On-site'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    Company_name = models.CharField(max_length=50,unique=True)
    Job_title = models.CharField(max_length=50)
    Job_decription = models.TextField(max_length=300)
    Which_skills_are_required = models.CharField(max_length=150)
    Required_career_level = models.CharField(max_length=100)
    Salary = models.IntegerField()
    Is_there_a_gender_for_this_job = models.CharField(max_length=150,choices=choice_gender,default='No Preference')
    Timings = models.CharField(max_length=150,choices=choice_timings,default='Remote')
    Place = models.CharField(max_length=150,choices=choice_sides,default='Remote')
    slug = models.SlugField(unique=True)
    Date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        self.slug = slug_create(self.Job_title)
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.Company_name}"

class job_apply_client(models.Model):
    Company_name = models.ForeignKey("jobslist.Job_Post_Card", on_delete=models.CASCADE,related_name='query')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    gender_choice = [
        ('Male','Male'),
        ('female','female'),
    ]
    Full_Name = models.CharField(max_length=50)
    Age = models.IntegerField()
    Qualification = models.CharField(max_length=50)
    Skills = models.CharField(max_length=50)
    Work_experience = models.CharField(max_length=50)
    Gender = models.CharField(max_length=10,choices=gender_choice,default='Select gender')
    Resume = models.FileField(upload_to='resume/') 
    Date = models.DateTimeField(auto_now_add=True)


class job_alerts(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    choice_career = [
        ('Intern/Student','Intern/Student'),
        ('Entry Level','Entry Level'),
        ('Experienced Professional','Experienced Professional'),
        ('Department Head','Department Head'),
    ]
    Keywords = models.CharField(max_length=50)
    Skills = models.CharField(max_length=50)
    Career_level = models.CharField(max_length=100,choices=choice_career,default='Intern/Student')
    Your_experience = models.CharField(max_length=50)
    Your_Expected_Salary = models.IntegerField()
    Date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user}"
