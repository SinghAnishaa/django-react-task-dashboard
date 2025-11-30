from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_tasks),                  # GET /api/tasks/
    path('add/', views.add_task),               # POST /api/tasks/add/
    path('complete/<int:pk>/', views.complete_task),  # POST /api/tasks/complete/1/
    path('delete/<int:pk>/', views.delete_task),      # DELETE /api/tasks/delete/1/
]
