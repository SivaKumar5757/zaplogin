# views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from zaplogin.forms import UserSignupForm,UserLoginForm,StepEmailForm,StepUsernameNameForm
from django.http import Http404,JsonResponse
from django.contrib import messages
from zaplogin.models import Zapmusic_user,TempSignup ,OTPVerification,ZapMusic_UserSession,PasswordResetOTP
from django.contrib.auth import login,logout
from django.core.cache import cache
from django.contrib.sessions.models import Session
import uuid, random
from django.utils import timezone
from django.utils.timezone import now
from datetime import timedelta
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
import threading

MAX_ATTEMPTS = 5 
LOCKOUT_TIME = 600

def print_all_sessions(request):
    sessions = Session.objects.all()
    for session in sessions:
        session_data = session.get_decoded()
        print(f"Session Key: {session.session_key}")
        print(f"Session Data: {session_data}")
        print("-" * 40)
def clear_user_sessions(id):
    sessions = Session.objects.all()
    for session in sessions:
        data = session.get_decoded()
        print(data)
        if str(id) == str(data.get('_auth_user_id')):
            session.delete()

def cleanup_old_temp_data():
    now = timezone.now()
    threshold_time = now - timedelta(days=1)
    TempSignup.objects.filter(created_at__lte=threshold_time).delete()
def cleanup_old_temp_otp():
    now = timezone.now()
    threshold_time = now - timedelta(seconds=300)
    OTPVerification.objects.filter(created_at__lte=threshold_time).delete()
def cleanup_old_reset_otp():
    now = timezone.now()
    threshold_time = now - timedelta(seconds=300)
    PasswordResetOTP.objects.filter(created_at__lte=threshold_time).delete()

class EmailThread(threading.Thread):
    def __init__(self, subject, message, html_message, from_email, recipient_list):
        super().__init__()
        self.subject = subject
        self.message = message
        self.html_message = html_message
        self.from_email = from_email
        self.recipient_list = recipient_list

    def run(self):
        email = EmailMultiAlternatives(
            subject=self.subject,
            body=self.message,
            from_email=self.from_email,
            to=self.recipient_list,
        )
        if self.html_message:
            email.attach_alternative(self.html_message, "text/html")
        email.send(fail_silently=False)

def send_async_email(otp, from_email,recipient_email):
    subject = "Your Sign-up Verification Code For Zap Music"
    recipient_html_message = render_to_string('emails/otp_email.html', {
        'otp': otp
    })
    
    recipient_message = (
    f"Hello,\n\n"
    f"Your Verification Code for Zapmusic Sign-up is: {otp}\n\n"
    f"This OTP is valid for a limited time and is required to complete your sign-up process. Please do not share it with anyone for security reasons.\n\n"
    f"If you did not request this OTP, please ignore this email or contact a Zaptian immediately for assistance.\n\n"
    f"Best regards,\nZapmusic Team\n"
    f"Visit our website: https://zapmusic.com\n"
    f"Privacy Policy: https://zapmusic.zaptian.com/privacy-policy\n"
    f"Terms of Service: https://zapmusic.zaptian.com/terms-of-service\n"
    f"&copy; 2025 Zapmusic. All rights reserved."
)



    EmailThread(subject, recipient_message, recipient_html_message, from_email, [recipient_email]).start()
def send_otp(email):
    otp = str(random.randint(100000, 999999))
    OTPVerification.objects.update_or_create(email=email, defaults={'otp': otp})
    send_async_email (
                otp=otp,
                from_email='Zap Music <noreply@zaptian.com>',
                recipient_email=email
                )
def send_reset_otp(email):
    otp = str(random.randint(100000, 999999))
    PasswordResetOTP.objects.update_or_create(email=email, defaults={'otp': otp})
    
    subject = "Your Password Reset Code for Zap Music"

    recipient_html_message = render_to_string('emails/reset_otp_email.html', {
        'otp': otp
    })

    recipient_message = (
    f"Hello,\n\n"
    f"Your Password Reset Code for Zapmusic is: {otp}\n\n"
    f"This OTP is valid for a limited time and is required to reset your password. Please do not share it with anyone for security reasons.\n\n"
    f"If you did not request this password reset, please ignore this email or contact a Zaptian immediately for assistance.\n\n"
    f"Best regards,\nZapmusic Team\n"
    f"Visit our website: https://zapmusic.com\n"
    f"Privacy Policy: https://zapmusic.zaptian.com/privacy-policy\n"
    f"Terms of Service: https://zapmusic.zaptian.com/terms-of-service\n"
    f"&copy; 2025 Zapmusic. All rights reserved."
    )


    EmailThread(subject, recipient_message, recipient_html_message, 'Zap Music <noreply@zaptian.com>', [email]).start()

def request_reset_otp(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == "POST":
        email = request.POST.get("email")
        if Zapmusic_user.objects.filter(email=email).exists():
            send_reset_otp(email)
            request.session["reset_email"] = email 
            return redirect("verify_reset_otp") 
        else:
            messages.error(request, "Email not found.")
    return render(request, "request_reset_otp.html")


def verify_reset_otp(request):
    if request.user.is_authenticated:
        return redirect('home')
    email = request.session.get("reset_email")
    cleanup_old_reset_otp()
    lockout_key = get_lockout_key(email)
    if cache.get(lockout_key):
        messages.error(request, "Too many failed attempts. Try again later.")
        return render(request, "locked.html")
    if not email:
        messages.error(request, "Session expired. Request OTP again.")
        return redirect("request_reset_otp")

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        try:
            otp_record = PasswordResetOTP.objects.get(email=email)
            if otp_record.otp == entered_otp and not (timezone.now() - otp_record.created_at).total_seconds() > 300:
                otp_record.delete() 
                request.session["reset_verified_email"] = email
                return redirect("reset_password") 
            else:
                attempts_key = get_login_attempts_key(email)
                attempts = cache.get(attempts_key, 0) + 1
                cache.set(attempts_key, attempts, LOCKOUT_TIME)

                if attempts >= MAX_ATTEMPTS:
                    cache.set(lockout_key, True, LOCKOUT_TIME) 
                    messages.error(request, "Too many failed attempts. Try again later.")
                    return redirect('reset_password')

                else:
                    messages.error(request, "Invalid or expired OTP.")
        except PasswordResetOTP.DoesNotExist:
            messages.error(request, "OTP not found. Request a new one.")

    return render(request, "verify_reset_otp.html")
def reset_password(request):
    if request.user.is_authenticated:
        return redirect('home')
    email = request.session.get("reset_verified_email")
    if not email:
        messages.error(request, "Session expired. Request OTP again.")
        return redirect("request_reset_otp")

    if request.method == "POST":
        new_password = request.POST.get("password")
        user = Zapmusic_user.objects.get(email=email)
        user.set_password(new_password)
        user.save()
        clear_user_sessions(user.id)
        del request.session["reset_verified_email"] 
        messages.success(request, "Password reset successful. You can log in now.")
        return redirect("login")
    
    return render(request, "reset_password.html")

def verify_otp(request):
    if request.user.is_authenticated:
        return redirect('home')
    email = request.session.get('otp_email')
    cleanup_old_temp_otp()
    lockout_key = get_lockout_key(email)
    if cache.get(lockout_key):
        messages.error(request, "Too many failed attempts. Try again later.")
        return render(request, "locked.html")
    if not email:
        messages.error(request, "Session expired. Please restart signup.")
        return redirect('signup', step=1)
    if request.session.get('signup_id') and request.session.get('verified_email')==email:
        messages.error(request, 'Already Verified The Email')
        return redirect('signup', step=2)

    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        try:
            otp_record = OTPVerification.objects.get(email=email)
            print(otp_record.otp,entered_otp)
            if otp_record.otp == entered_otp  and not (timezone.now() - otp_record.created_at).total_seconds() > 300:
                otp_record.delete() 
                request.session['verified_email'] = email
                temp_signup_id = request.session.get('signup_id')
                if temp_signup_id:
                    TempSignup.objects.update_or_create(signup_id=temp_signup_id, defaults={'email': email})
                else:
                    signup_id = str(uuid.uuid4())
                    TempSignup.objects.create(signup_id=signup_id, email=email)
                    request.session['signup_id'] = signup_id
                
                return redirect('signup', step=2)
            else:
                attempts_key = get_login_attempts_key(email)
                attempts = cache.get(attempts_key, 0) + 1
                cache.set(attempts_key, attempts, LOCKOUT_TIME)

                if attempts >= MAX_ATTEMPTS:
                    cache.set(lockout_key, True, LOCKOUT_TIME) 
                    messages.error(request, "Too many failed attempts. Try again later.")
                    return redirect('signup', step=1)

                else:
                    messages.error(request, "Invalid or expired OTP.")
        except OTPVerification.DoesNotExist:
            messages.error(request, "OTP not found. Request a new one.")

    return render(request, 'verify_otp.html')

def signup(request, step=1):
    if request.user.is_authenticated:
        return redirect('home')
    if step == 1:
        cleanup_old_temp_data()
        if request.method == 'POST':
            form = StepEmailForm(request.POST)
            if form.is_valid():
                email = form.cleaned_data['email']
                temp_signup_id = request.session.get('signup_id')

                email_exists_in_users = Zapmusic_user.objects.filter(email=email).exists()
                email_exists_in_temp = TempSignup.objects.filter(email=email).exclude(signup_id=temp_signup_id).exists()

                if email_exists_in_users or email_exists_in_temp:
                    messages.error(request, 'Email already exists.')
                else:
                    if request.session.get('verified_email')!=email:
                        send_otp(email) 
                        request.session['otp_email'] = email 
                        return redirect('verify_otp')
                    return redirect('signup', step=2)                     
        else:
            form = StepEmailForm()
        return render(request, 'signupstep1.html', {'form': form})


    elif step == 2:
        signup_id = request.session.get('signup_id')
        if not signup_id:
            messages.error(request, 'Session expired. Please restart signup.')
            return redirect('signup', step=1)
        
        if request.method == 'POST':
            form = StepUsernameNameForm(request.POST)
            if form.is_valid():
                name = form.cleaned_data['name']
                try:
                    signup_data = TempSignup.objects.get(signup_id=signup_id)
                    signup_data.name = name
                    signup_data.save()
                    return redirect('signup', step=3)
                except:
                    messages.error(request, 'Session expired. Please restart signup.')
                    return redirect('signup', step=1)

        else:
            form = StepUsernameNameForm()
        return render(request, 'signupstep2.html', {'form': form})

    elif step == 3:
        signup_id = request.session.get('signup_id') 

        if not signup_id:
            messages.error(request, 'Session expired. Please restart signup.')
            return redirect('signup', step=1) 
        try:
            signup_data = TempSignup.objects.get(signup_id=signup_id) 
        except TempSignup.DoesNotExist:
            messages.error(request, 'Invalid signup session. Please restart signup.')
            return redirect('signup', step=1)
        if not signup_data.name:
            messages.error(request, 'Please complete step 2 first (name required).')
            return redirect('signup', step=2)

        if request.method == 'POST':
            form_data = request.POST.copy()
            form_data["email"]=signup_data.email
            form_data["name"]=signup_data.name
            form = form = UserSignupForm(form_data, request.FILES)
            if form.is_valid():
                user = form.save(commit=False)
                user.set_password(form.cleaned_data['password']) 
                user.save()  
                signup_data.delete()  
                del request.session['signup_id'] 
                del request.session['verified_email']
                login(request, user)                
                return redirect('home')
            else:
                messages.error(request, 'Please correct the errors below.')
        else:
            form = UserSignupForm()

        return render(request, 'signup.html', {'form': form})
    else:
        raise Http404("Step not found.")
    
def get_login_attempts_key(email):
    return f"login_attempts_{email}"
def get_lockout_key(email):
    return f"lockout_{email}"
def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            lockout_key = get_lockout_key(email)
            if cache.get(lockout_key):
                messages.error(request, "Too many failed attempts. Try again later.")
                return render(request, "locked.html")
            try:
                user = Zapmusic_user.objects.get(email=email)
            except Zapmusic_user.DoesNotExist:
                user = None
            if user and user.check_password(password):
                login(request, user)
                cache.delete(get_login_attempts_key(email)) 
                return redirect(request.GET.get("next", "home"))
            else:
                attempts_key = get_login_attempts_key(email)
                attempts = cache.get(attempts_key, 0) + 1
                cache.set(attempts_key, attempts, LOCKOUT_TIME)

                if attempts >= MAX_ATTEMPTS:
                    cache.set(lockout_key, True, LOCKOUT_TIME) 
                    messages.error(request, "Too many failed attempts. Try again later.")
                    return render(request, "locked.html")

                else:
                    messages.error(request, "Invalid credentials.")

    else:
        form = UserLoginForm()

    return render(request, "login.html", {"form": form})



def user_logout(request):    
    logout(request)
    return redirect('start')  


def can_play_audio(request):
    user_session = ZapMusic_UserSession.objects.filter(user=request.user).first()
    
    if not user_session:
        return False 

    if user_session.suspended:
        return False 
    
    return user_session.is_main_session(request.session.session_key)


def play_audio(request):
    user_session, _ = ZapMusic_UserSession.objects.get_or_create(user=request.user)

    if user_session.suspended:
        return JsonResponse({"status": "error", "message": "Your session is suspended. You cannot play audio."})

    if user_session.main_session_key == request.session.session_key:
        return JsonResponse({"status": "playing"})
    
    user_session.main_session_key = request.session.session_key
    user_session.save()

    return JsonResponse({"status": "playing", "message": "Other sessions are now viewers."})
    

def suspend_user_session(user):
    user_session = ZapMusic_UserSession.objects.filter(user=user).first()
    if user_session:
        user_session.suspended = True
        user_session.save()

def unsuspend_user_session(user):
    user_session = ZapMusic_UserSession.objects.filter(user=user).first()
    if user_session:
        user_session.suspended = False
        user_session.save()

def check_main_session(request,user):
    user_session = ZapMusic_UserSession.objects.filter(user_id=user).first()
    is_main = user_session and user_session.main_session_key == request
    return is_main
def locked_view(request):
    return render(request, 'locked.html')