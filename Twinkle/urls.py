"""
URL configuration for Twinkle project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from app import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('views/',views.index),
    path('sample/',views.sample),
    path('sum_of_two/<int:a>/<int:b>/',views.sum_of_two),
    path('greater_then/<int:n>/',views.greater_then),
    path('lower_case/<str:n>/',views.lower_case),
    path('even_odd/<int:n>/',views.even_odd),
    path('vowel/<str:ch>/',views.vowel),
    path('length_of_number/<int:num>/',views.length_of_number),
    path('leap_year/<int:year>/',views.leap_year),
    path('string/<str:str>/',views.string),
    path('employees/',views.employee),
    path('all_products/',views.all_products),
    path('recipes/', views.all_recipes),
    path('homee/',views.homee)
    
]
