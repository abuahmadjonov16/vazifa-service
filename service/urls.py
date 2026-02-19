from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/category/<int:category_id>/', views.category_services),
    path('service/<int:service_id>/', views.service_detail),
    path('services/mechanic/<int:mechanic_id>/', views.mechanic_services),
    path('mechanic/<int:mechanic_id>/', views.mechanic_detail),
]
