from django.contrib.auth.decorators import login_required
from django.urls import path,include
from zapapp import views

urlpatterns = [
    path('home/',views.home, name='home'),
    path('',views.start,name="start"),
    path('guest/',views.guest,name="guest"),
    path("search/<str:query>/", views.search_view, name="search"),
    path("search/",views.guest,name="search"),
    path("explore/",views.explore,name="explore")
]