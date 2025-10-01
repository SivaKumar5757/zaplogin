#this work one time after login
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from zaplogin.models import ZapMusic_UserSession

@receiver(user_logged_in)
def save_session_key_after_login(sender, request, user, **kwargs):
    print(request.session.session_key)
    if not request.session.session_key:
        request.session.save() 
    user_session, created = ZapMusic_UserSession.objects.get_or_create(user=user)    
    if not user_session.suspended:
        user_session.main_session_key = request.session.session_key
        user_session.save()
