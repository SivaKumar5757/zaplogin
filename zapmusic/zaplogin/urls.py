from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.urls import path,include
from zaplogin import views
from django.shortcuts import redirect

def redirect_to_login(request):
    return redirect('login')
urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup_process_step<int:step>/', views.signup, name='signup'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('login/',views.user_login, name='login'),
    path('logout/',views.user_logout,name="logout"),
    path("request-reset-otp/", views.request_reset_otp, name="request_reset_otp"),
    path("verify-reset-otp/", views.verify_reset_otp, name="verify_reset_otp"),
    path("reset-password/", views.reset_password, name="reset_password"),
    path('', include('allauth.socialaccount.providers.google.urls')),
]