from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Notification


class Command(BaseCommand):
    help = 'Create test notifications for testing the notification system'

    def handle(self, *args, **options):
        # Get the first user
        user = User.objects.first()
        
        if not user:
            self.stdout.write(self.style.ERROR('No users found in database'))
            return
        
        # Create test notifications
        Notification.objects.create(
            user=user,
            notification_type='message',
            title='Welcome to SkillSwap!',
            message='This is a test notification to demonstrate the notification system.',
            link='/network/',
            is_read=False
        )
        
        Notification.objects.create(
            user=user,
            notification_type='exchange_request',
            title='New Exchange Request',
            message='Someone wants to exchange skills with you!',
            link='/learning-hub/',
            is_read=False
        )
        
        Notification.objects.create(
            user=user,
            notification_type='session_scheduled',
            title='Session Scheduled',
            message='Your skill exchange session has been scheduled for tomorrow.',
            link='/learning-hub/',
            is_read=False
        )
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created 3 test notifications for user: {user.username}'))
