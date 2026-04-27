from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from students import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_redirect, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='students/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('fill-exam-form/', views.fill_exam_form, name='fill_exam_form'),
    path('success/', views.success, name='success'),
]
