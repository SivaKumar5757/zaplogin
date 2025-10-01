from django.contrib import admin
from .models import Zapmusic_user,ZapMusic_UserSession

@admin.register(Zapmusic_user)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'name', 'is_active', 'is_verified', 'date_joined')
    search_fields = ('email', 'name')
    list_filter = ('is_active', 'is_verified')
    ordering = ('-date_joined',)


@admin.register(ZapMusic_UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'main_session_key', 'suspended')  # Display key fields
    search_fields = ('user__email', 'user__username')  # Allow searching by user details
    list_filter = ('suspended',)  # Filter suspended sessions
    ordering = ('-id',)  # Order by most recent session first
