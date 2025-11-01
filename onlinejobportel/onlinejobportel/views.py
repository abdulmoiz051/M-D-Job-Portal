from django.shortcuts import redirect,render
from django.http import request


def browser_index(reqeust):
    return render(request,'index.html')