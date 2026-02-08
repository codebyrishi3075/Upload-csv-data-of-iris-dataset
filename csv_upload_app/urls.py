from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload/', views.upload_csv, name='upload_csv'),
    path('csv-list/', views.csv_data_list, name='csv_list'),
    
]
