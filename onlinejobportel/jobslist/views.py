from django.shortcuts import render,redirect,get_object_or_404,get_list_or_404
from django.http import HttpResponse,request
from .forms import custom_user_for_register_form,job_posting_form,job_client_form,custom_user_update_form,job_alert_form
from .models import Job_Post_Card,job_apply_client,custom_user,job_alerts
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView,UpdateView,DeleteView
from django.views.decorators.cache import never_cache
from django.contrib.auth import get_user_model
import math
# Create your views here.

def first_app_view(request):
    return render(request,'first_app.html')

@never_cache
def register(request):
    if request.method == "POST":
        form = custom_user_for_register_form(request.POST,request.FILES)
        if form.is_valid():
            add = form.save(commit=False)
            add.set_password(form.cleaned_data['password1'])
            add.save()
            login(request,add)
            return redirect('first_app_view')
    else:
        form = custom_user_for_register_form()
    context = {
        "form":form
    }
    return render(request,'registration/register.html',context)


def jobs_card_list_view(request):
    no_of_card = 2
    page = request.GET.get('page')
    if page is None:
        page = 1
    else:
        page = int(page)
    query = Job_Post_Card.objects.all().order_by('-Date')
    lenght_of_page = len(query)
    query = query[(page-1) * no_of_card:page * no_of_card]

    if page>1:
        minus = page-1
    else:
        minus = None

    if page<math.ceil(lenght_of_page/no_of_card):
        plus = page+1
    else:
        plus = None
    return render(request,'jobs_card.html',{"jobs":query,"plus":plus,"minus":minus})

def job_full_details_view(request,slug_id):
    job = Job_Post_Card.objects.filter(slug=slug_id)
    context = {
        "job":job 
    }
    return render(request,'jobs_details.html',context)

#This is for job post not job apply
def job_post_view(request):
    if request.method == 'POST':
        form = job_posting_form(request.POST,request.FILES)
        if form.is_valid():
            wait = form.save(commit=False)
            wait.user = request.user
            wait.save()
            return redirect('jobs')
        
    user = request.user
    if not user.is_authenticated:
        return redirect('login')
    else:
        form = job_posting_form()
    context = {
        "form":form
    }
    return render(request,'job_post_form.html',context)

#This is for job post card update
@login_required
def job_post_view_update(request,id_update):
    query = get_object_or_404(Job_Post_Card,pk=id_update,user = request.user)
    if request.method == 'POST':
        form = job_posting_form(request.POST,request.FILES,instance=query)
        if form.is_valid():
            wait = form.save(commit=False)
            wait.user = request.user
            wait.save()
            return redirect('jobs')
    else:
        form = job_posting_form(instance=query)
    context = {
        "form":form
    }
    return render(request,'job_post_form.html',context)

#This view for delete post not form
@login_required
def job_post_delete(request,id_delete):
    query = get_object_or_404(Job_Post_Card,pk=id_delete) 
    if request.method == "POST":
        query.delete()
        return redirect('jobs')
    return render(request,'job_post_delete.html')

#This is for job apply form
@login_required
def job_client_form_for_job_view(request,job_id):
    select_with_view_for_job_field = Job_Post_Card.objects.get(pk=job_id)
    if request.method == 'POST':
        form = job_client_form(request.POST,request.FILES)
        if form.is_valid():
            set_user = form.save(commit=False)
            set_user.user = request.user
            set_user.Company_name = select_with_view_for_job_field 
            set_user.save()
            return redirect('first_app_view')
    user = request.user
    if not user.is_authenticated:
        return redirect('login')
    else:
        form = job_client_form()
    context = {
        "form":form
    }
    return render(request,'job_client_form.html',context)

#This function is for profile model query
def profile_configration(request):
    return render(request,'profile_conf.html')

#This profile is for profile update
@login_required
def profile_configration_update(request,update_custom):
    query = get_object_or_404(custom_user,pk=update_custom)
    if request.method == "POST":
        form = custom_user_update_form(request.POST,request.FILES,instance=query)
        if form.is_valid():
            form.cleaned_data
            form.save()
            return redirect("profile")
    else:
        form = custom_user_update_form(instance=query)
    context = {
        "form":form,
        "query":query
    }  
    return render(request,'update_profile.html',context)

#This function is for search bar for query show in templates by using lockups
def search_query(request):
    jobs_serach = request.GET['search']
    jobs = Job_Post_Card.objects.filter(Job_title__icontains = jobs_serach).order_by('Date')
    
    if len(jobs_serach)>=20:
        jobs_serach = "This is not match and this was too longer"

    context = {
        "jobs":jobs,
        "job_search":jobs_serach,
    }
    return render(request,'search.html',context)

#This class is for query set of job alert model
class job_alert_query_class(ListView):
    queryset = job_alerts.objects.all().order_by('Date')
    template_name = 'job_alert_query.html'
    context_object_name = 'query'

#This function is for job alert post form 
@login_required
def job_alert_view(request):
    if request.method == "POST":
        form = job_alert_form(request.POST)
        if form.is_valid():
            new = form.save(commit=False)
            new.user = request.user
            new.save()
            return redirect('notif')
    else:
        form = job_alert_form()
    context = {
        "form":form
    }
    return render(request,'job_alert_form.html',context)

#This function is for job alert update
@login_required
def job_alert_update(request,id_alert):
    query = get_object_or_404(job_alerts,pk=id_alert,user = request.user)
    if request.method == "POST":
        form = job_alert_form(request.POST,instance=query)
        if form.is_valid():
            form.cleaned_data
            form.save()
            return redirect('notif')
    else:
        form = job_alert_form(instance=query)
    return render(request,'job_alert_form.html',{"form":form})

#This function is for alert data delete
@login_required
def alert_delete(request,alert_delete):
    query = get_object_or_404(job_alerts,pk=alert_delete)
    query.delete()
    return redirect('notif')

# This function is for message job alert
def job_alert_message_query(request,query_id):
    query = job_alerts.objects.filter(pk=query_id).order_by('Date')
    context={
        "query":query,
    }
    return render(request,'jobs_apply_query_company.html',context)

# This function is for about page
def about(request):
    return render(request,'about.html')

#This is the showcase of which one is apply in our country
def job_post_passed_navebar(request,company_id):
    query = job_apply_client.objects.filter(Company_name = company_id)
    return render(request,'testing.html',{"query":query})

def final_job_post_id(request):
    no_of_card = 3
    page = request.GET.get("page")
    if page is None:
        page = 1
    else:
        page = int(page)

    query = Job_Post_Card.objects.all().order_by('-Date')
    querys = query[(page-1) * no_of_card:page * no_of_card]
    lenght_of_page = len(query)

    if page>1:
        minus = page-1
    else:
        minus = None

    if page<math.ceil(lenght_of_page/no_of_card):
        plus = page+1
    else:
        plus = None

    context = {
        "querys":querys,
        "minus":minus,
        "plus":plus
      }
    return render(request,'company_id.html',context)

@login_required
def delete_apply_candidate(request,delete):
    query = get_object_or_404(job_apply_client,pk = delete)
    if request.method == "POST":
        query.delete()
        return redirect('company')
    return render(request,'delete_can.html')