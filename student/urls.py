from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('students/', views.student_list,name='student_list'),
    path('students/add', views.student_add,name='student_add'),
    path('students/add/<int:id>', views.add_feedback,name='add_feedback'),
    path('feedback/', views.feedback,name='feedback'),
    path('api/feedback/', views.feedback_ser),
    ]