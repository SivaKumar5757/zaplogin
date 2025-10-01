from django.shortcuts import redirect
#this orks each time after login
class SignupSessionCleanupMiddleware:
    """Middleware to remove signup session data when navigating away from signup pages."""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        guest_pages = ["/", "/guest/", "/about/", "/contact/"]  
        # signup_pages = ["/accounts/signup/", "/verify-otp/"] 
        
        if request.path in guest_pages:
            request.session.pop("signup_id", None)
            request.session.pop("otp_email", None)
            request.session.pop("verified_email", None)
            request.session.pop("reset_verified_email", None)

        
        response = self.get_response(request)
        return response
# from django.utils.deprecation import MiddlewareMixin
# from zaplogin.models import ZapMusic_UserSession

# class SaveSessionKeyMiddleware(MiddlewareMixin):
#     def process_request(self, request):
#         if request.user.is_authenticated:
#             user_session, created = ZapMusic_UserSession.objects.get_or_create(user=request.user)     
#             if not user_session.suspended and not user_session.main_session_key:
#                 if not request.session.session_key:
#                     request.session.save()  # Ensure session key is set

#                 user_session.main_session_key = request.session.session_key
#                 user_session.save()
#                 print(f"🔹 Middleware: Session Key Updated {user_session.main_session_key}")
