from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib.auth import get_user_model
from zaplogin.models import ZapMusic_UserSession


class MyAccountAdapter(DefaultAccountAdapter):
    def is_open_for_signup(self, request):
        return True


User = get_user_model()

class MySocialAccountAdapter(DefaultSocialAccountAdapter):

    def pre_social_login(self, request, sociallogin):
        email = sociallogin.user.email
        if not email:
            return
        try:
            existing_user = User.objects.get(email=email)
            sociallogin.connect(request, existing_user)
            if existing_user.username == email.split('@')[0]:
                existing_user.username = self.generate_unique_username()
                existing_user.save()
        except User.DoesNotExist:
            pass

    def generate_unique_username(self):
        base_number = 17052006
        user_count = User.objects.count()
        username = str(base_number + user_count + 1)

        while User.objects.filter(username=username).exists():
            user_count += 1
            username = str(base_number + user_count + 1)
        return username


    def save_user(self, request, sociallogin, form=None):
        user = sociallogin.user
        extra_data = sociallogin.account.extra_data

        if not user.username or user.username == user.email.split('@')[0]:
            user.username = self.generate_unique_username()

        new_name = extra_data.get('name', '')
        new_profile_picture = extra_data.get('picture', '')

        if user.name != new_name:
            user.name = new_name
        if user.profile_picture != new_profile_picture:
            user.profile_picture = new_profile_picture

        user.save()
        return user

