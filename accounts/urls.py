from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                # 🏠 Home page
    path('signup/', views.signup, name='signup'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
]
