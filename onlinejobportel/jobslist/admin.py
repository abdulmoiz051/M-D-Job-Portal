from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import custom_user,Job_Post_Card,job_apply_client,job_alerts
# Register your models here.

admin.site.register(Job_Post_Card)
admin.site.register(job_apply_client)
admin.site.register(job_alerts)

@admin.register(custom_user)
class user_custom_class_admin_site(UserAdmin):
    pass