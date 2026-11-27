"""
Script to create test notifications for testing the notification system.
Run this with: python manage.py shell < create_test_notification.py
"""

from django.contrib.auth.models import User
from core.models import Notification

# Get the first user (or change this to your username)
try:
    user = User.objects.first()
    if user:
        # Create a test notification
        Notification.objects.create(
            user=user,
            notification_type='message',
            title='Welcome to SkillSwap!',
            message='This is a test notification to demonstrate the notification system.',
            link='/network/',
            is_read=False
        )
        
        # Create another one
        Notification.objects.create(
            user=user,
            notification_type='exchange_request',
            title='New Exchange Request',
            message='Someone wants to exchange skills with you!',
            link='/learning-hub/',
            is_read=False
        )
        
        print(f"✓ Created 2 test notifications for user: {user.username}")
    else:
        print("✗ No users found in database")
except Exception as e:
    print(f"✗ Error: {e}")
