from django.urls import path
from . import views

app_name = 'registrations'
urlpatterns = [
    path('new/', views.edit, name='create'),
    path('<int:registration_id>/edit/', views.edit, name='edit'),
    path('<int:registration_id>/cancel/', views.cancel, name='cancel'),
    path('', views.registration_list, name='list'),
    path('<int:registration_id>/', views.registration_detail, name='detail'),
]