from django.urls import path
from . import views
from .views import job_alert_query_class
urlpatterns = [
    path('', views.first_app_view, name="first_app_view"),
    path('Create_account/', views.register, name="register"),
    path('About/', views.about, name="about"),
    path('<slug:slug_id>/List/', views.job_full_details_view, name="full"),
    path('Job_Post/', views.job_post_view, name="job_post"),
    path('<int:job_id>/Job_form/', views.job_client_form_for_job_view, name="job_client"),
    path('<int:id_update>/Post_update/', views.job_post_view_update, name="update_post"),
    path('<int:id_delete>/Post_delete/', views.job_post_delete, name="delete_post"),
    path('Jobs_list/', views.jobs_card_list_view, name="jobs"),
    path('Profile_page/', views.profile_configration, name="profile"),
    path('Search', views.search_query, name="search"),
    path('Job_alert_form/', views.job_alert_view, name="alert_form"),
    path('Job_notifications/', job_alert_query_class.as_view(), name="notif"),
    path('<int:update_custom>/Profile_update/', views.profile_configration_update, name="profile_update"),
    path('<int:id_alert>/Update/', views.job_alert_update, name="alert_update"),
    path('<int:query_id>/Job_apply_list/', views.job_alert_message_query, name="message"),
    path('<int:alert_delete>/Delete/', views.alert_delete, name="alert_delete"),
    path('<int:company_id>/testing/',views.job_post_passed_navebar, name='testing'),
    path('final/',views.final_job_post_id, name='company'),
    path('<int:delete>/delete',views.delete_apply_candidate, name='delete_can')
]