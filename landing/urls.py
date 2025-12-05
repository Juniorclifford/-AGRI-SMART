from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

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
    path('user_home/', views.user_home, name='user_home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('ai_detection/', views.ai_detection, name='ai_detection'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
