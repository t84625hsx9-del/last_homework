from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DetailView
from .forms import MyUserCreationForm, MyUserUpdateForm
from .models import User
from django.contrib.auth.mixins import LoginRequiredMixin

class UserCreateView(CreateView):
    model=User
    form_class=MyUserCreationForm
    success_url=reverse_lazy('signup')
    template_name='users/create.html'


class UserUpdateView(LoginRequiredMixin,UpdateView):
    model=User
    form_class=MyUserUpdateForm
    template_name='users/update.html'
    login_url = '/login/' 

    def get_success_url(self):
    # self.object — это тот самый юзер, которого мы только что обновили
        return reverse_lazy('profile', kwargs={'pk': self.object.pk})
    

class UserDetailView(DetailView):
    model=User
    template_name='users/detail.html'
    context_object_name='user'

