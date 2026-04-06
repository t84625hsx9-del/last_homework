from .views import UserCreateView, UserUpdateView, UserDetailView
from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LoginView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', UserCreateView.as_view(), name='signup'),
    path('login', LoginView.as_view(template_name='users/login.html'), name='login'),
    path('profile/int:pk/detail', UserDetailView.as_view(), name='detail'),
    path('profile/int:pk/update', UserUpdateView.as_view(), name='update')
]