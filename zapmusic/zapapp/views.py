from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from zaplogin.views import check_main_session
from .constants import CATEGORY, EXPLORE 

@login_required
def home(request):
    is_main_session = check_main_session(request.session.session_key,user=request.user.id)
    return render(
        request,"home.html", 
        {"user": request.user,"is_main_session":is_main_session,"explore":EXPLORE, "category": CATEGORY}
    )

def guest(request):
    if request.user.is_authenticated:
        return redirect("home")
    return render(request,"guest.html",{"explore":EXPLORE,"category":CATEGORY})

def start(request):
    return redirect("home" if request.user.is_authenticated else "guest")

def search_view(request, query):
    results=[]
    template="home.html" if request.user.is_authenticated else "guest.html"
    return render(request,template,{"query":query,"results":results})

def explore(request):
    base_template = "template.html" if request.user.is_authenticated else "guesttemplate.html"
    return render(request, "explore.html", {"base_template": base_template, "explore": EXPLORE, "category": CATEGORY})
