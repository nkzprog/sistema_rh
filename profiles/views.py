# from django.shortcuts import render
from profiles.models import CollaboratorProfile
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import CollaboratorModelForm
from django.urls import reverse_lazy, reverse

class CollaboratorView(ListView):
    model = CollaboratorProfile
    template_name = 'collaborator_list.html'
    context_object_name = 'collaborators'


class CollaboratorDetailView(LoginRequiredMixin, DetailView):
    model = CollaboratorProfile
    template_name = 'collaborator_detail.html'


class CollaboratorCreateView(LoginRequiredMixin, CreateView):
    model = CollaboratorProfile
    form_class = CollaboratorModelForm
    template_name = 'collaborator_form.html'
    success_url = reverse_lazy('collaborator-list')

class CollaboratorUpdateView(LoginRequiredMixin, UpdateView):
    model = CollaboratorProfile
    form_class = CollaboratorModelForm
    template_name = 'collaborator_form.html'


    def get_success_url(self):
        url_direct = reverse('collaborator-detail', kwargs={'pk': self.object.pk})

        return url_direct
    

class CollaboratorDeleteView(LoginRequiredMixin, DeleteView):
    model = CollaboratorProfile
    template_name = 'collaborator_confirm_delete.html'
    success_url = reverse_lazy('collaborator-list')