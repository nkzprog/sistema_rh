from django.contrib import admin
from profiles.models import CollaboratorProfile

class CollaboratorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'job_title', 'department', 'start_date', 'bio')
    # Campo de busca para nome de usuário ou cargo.
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'job_title')


admin.site.register(CollaboratorProfile, CollaboratorProfileAdmin)