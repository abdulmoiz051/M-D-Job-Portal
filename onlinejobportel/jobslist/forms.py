from .models import custom_user,Job_Post_Card,job_apply_client,job_alerts
from django import forms
from django.contrib.auth.forms import UserCreationForm
#Create your form here

class custom_user_for_register_form(UserCreationForm):
    class Meta:
        model = custom_user
        fields = ['Profile','username','email','Phone_number','Education','Skills','password1','password2']

class job_posting_form(forms.ModelForm):
    class Meta:
        model = Job_Post_Card
        fields = ['Company_name','Job_title','Job_decription','Which_skills_are_required','Salary','Timings','Place','Is_there_a_gender_for_this_job']

class job_client_form(forms.ModelForm):
    class Meta:
        model = job_apply_client
        fields = ['Full_Name','Age','Qualification','Skills','Work_experience','Gender']
        fields.append('Resume')

class custom_user_update_form(forms.ModelForm):
    class Meta:
        model = custom_user
        fields = ['Profile','Education','Skills']


class job_alert_form(forms.ModelForm):
    class Meta:
        model = job_alerts
        fields = ['Keywords','Skills','Career_level','Your_experience','Your_Expected_Salary']
