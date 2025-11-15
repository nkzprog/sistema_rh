from django.contrib import admin
from django.urls import path
from profiles.views import CollaboratorView, CollaboratorDetailView, CollaboratorCreateView, CollaboratorUpdateView, CollaboratorDeleteView
from registration.views import register_view, login_view, logout_view

urlpatterns = [
    # Page Admin
    path('admin/', admin.site.urls),
    # Page Lista de Colaboradores
    path('colaboradores/', CollaboratorView.as_view(), name='collaborator-list'),
    # Page Detalhes de um Colaborador
    path('colaboradores/<int:pk>/', CollaboratorDetailView.as_view(), name='collaborator-detail'),
    # Page Novo Colaborador
    path('colaboradores/novo/', CollaboratorCreateView.as_view(), name='collaborator-create'),
    # Page Editar Colaborador
    path('colaboradores/<int:pk>/editar/', CollaboratorUpdateView.as_view(), name='collaborator-update'),
    # Page Excluir Colaborator
    path('colaboradores/<int:pk>/excluir/', CollaboratorDeleteView.as_view(), name='collaborator-delete'),
    path('registro/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]
