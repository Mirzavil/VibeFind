# main/urls.py

from django.urls import path
from . import views, api_views

urlpatterns = [
    path('', views.home, name='home'),
    path('results/', views.results, name='results'),
    path('about/', views.about, name='about'),
    path('privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path("api/recommendations/", api_views.recommendation_api, name="recommendation_api"),
]
