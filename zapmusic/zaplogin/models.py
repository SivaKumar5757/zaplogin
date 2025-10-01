from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager,AbstractUser
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class Zapmusic_user(AbstractBaseUser, PermissionsMixin):  
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=150, unique=True, blank=True,null=True)
    name = models.CharField(max_length=30)
    email = models.EmailField(max_length=254, unique=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    last_login = models.DateTimeField(null=True, blank=True)
    is_staff = models.BooleanField(default=False) 
    is_superuser = models.BooleanField(default=False) 

    objects = UserManager()

    USERNAME_FIELD = 'email'  
    REQUIRED_FIELDS = ['name']

    class Meta:
        db_table = 'zapmusic_user'

    def save(self, *args, **kwargs):
        if not self.username:
            self.username = self.generate_unique_username()
        super().save(*args, **kwargs)

    @classmethod
    def generate_unique_username(cls):
        base_number = 17052006
        user_count = cls.objects.count()  
        new_username = str(base_number + user_count + 1)

        while cls.objects.filter(username=new_username).exists():
            user_count += 1
            new_username = str(base_number + user_count + 1)
        return new_username
    def __str__(self):
        return self.username if self.username else self.email


class TempSignup(models.Model):
    signup_id = models.CharField(max_length=255, unique=True)
    email = models.EmailField(unique=True,null=True)
    name = models.CharField(max_length=255)
    password = models.CharField(max_length=255) 
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return self.email

class OTPVerification(models.Model):
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return (timezone.now() - self.created_at).total_seconds() > 300
class PasswordResetOTP(models.Model):
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return (timezone.now() - self.created_at).total_seconds() > 300


class ZapMusic_UserSession(models.Model):
    user = models.OneToOneField('zaplogin.zapmusic_user', on_delete=models.CASCADE)
    main_session_key = models.CharField(max_length=40, blank=True, null=True)
    suspended = models.BooleanField(default=False)
    class Meta:
        db_table = "zapmusic_usersession"

    def is_main_session(self, session_key):
        return self.main_session_key == session_key and not self.suspended
    def __str__(self):
        return str(self.main_session_key)