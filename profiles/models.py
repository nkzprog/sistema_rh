from django.db import models
from django.contrib.auth.models import User

class CollaboratorProfile(models.Model):
    """
    Este modelo estende o User padrão do Django com informações
    específicas de um colaborador da ConnectaHub.
    """
    # Relação um-para-um com o modelo de usuário padrão do Django.
    # O 'on_delete=models.CASCADE' significa que se um User for deletado,
    # seu perfil associado também será.
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    job_title = models.CharField(max_length=100, blank=True, null=True)

    department = models.CharField(max_length=100, blank=True, null=True)

    start_date = models.DateField(blank=True, null=True)
    
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        # Exibição no painel de Admin do Django
        # Melhor identificação.
        return f"{self.user.get_full_name()} ({self.job_title})"

    @property
    def full_name(self):
        # Facilitra o acesso ao nome completo do usuário.
        # No template = {{ profile.full_name }}.
        return self.user.get_full_name()
