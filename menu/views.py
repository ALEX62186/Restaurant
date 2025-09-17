from django.shortcuts import render, redirect, get_object_or_404
from .models import Menu
from .forms import MenuForm
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy


# Create your views here.

def menu_list_view(request):
    menu = Menu.objects.all()
    return render(request, 'menu/menu_list.html', {'menu': menu})

class ThreadCreateView(LoginRequiredMixin, CreateView):
    model = Menu  # Виправлено: створюємо тему
    form_class = MenuForm
    template_name = 'menu/menu_create.html'
    success_url = reverse_lazy('forum:forum')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
