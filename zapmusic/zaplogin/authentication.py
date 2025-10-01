# from django.contrib.sessions.models import Session
# from django.utils.timezone import now

# # Get all active sessions
# sessions = Session.objects.filter(expire_date__gt=now())

# for session in sessions:
#     data = session.get_decoded()  # Decode session data
#     print(f"Session Key: {session.session_key}, Data: {data}")
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

User = get_user_model()

class EmailOrUsernameAuthBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        user = None
        if '@' in username:
            try:
                user = User.objects.get(email=username)
            except User.DoesNotExist:
                return None
        if user and user.check_password(password):  # Django's built-in password verification
            return user
        return None
