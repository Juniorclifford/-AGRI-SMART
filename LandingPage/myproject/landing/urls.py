from django.urls import path
from . import views

urlpatterns = [
    # public
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('diseases/', views.diseases, name='diseases'),
    path('contact/', views.contact, name='contact'),
    
     
    #  Auth
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    
    # After Login
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('ai_detection/', views.ai_detection, name='ai_detection'),
]
