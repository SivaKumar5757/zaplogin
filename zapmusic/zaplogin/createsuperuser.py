from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password

# Get the custom user model
User = get_user_model()

# Create the superuser manually
user = User(
    email='superuser@example.com',
    username='superuser',
    name='Super User',
    is_staff=True,
    is_superuser=True,
    is_active=True
)

# Manually hash the password
user.password = make_password('superuserpassword')

# Save the superuser to the database
user.save()
