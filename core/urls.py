from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Password reset (Django built-in flow)
    path('password-reset/',
         auth_views.PasswordResetView.as_view(
             template_name='core/password_reset.html',
             email_template_name='core/password_reset_email.html',
             subject_template_name='core/password_reset_subject.txt',
             success_url='/password-reset/sent/',
         ),
         name='password_reset'),
    path('password-reset/sent/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='core/password_reset_done.html',
         ),
         name='password_reset_done'),
    path('password-reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='core/password_reset_confirm.html',
             success_url='/password-reset/complete/',
         ),
         name='password_reset_confirm'),
    path('password-reset/complete/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='core/password_reset_complete.html',
         ),
         name='password_reset_complete'),

    # Authenticated pages
    path('dashboard/', views.dashboard, name='dashboard'),
    path('network/', views.network, name='network'),

    # Profile
    path('profile/', views.my_profile, name='my_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    # Messaging
    path('messages/', views.messages_list, name='messages_list'),
    path('messages/<str:username>/', views.conversation, name='conversation'),
    path('learning-hub/', views.learning_hub, name='learning_hub'),

    # Notifications
    path('notifications/', views.all_notifications, name='all_notifications'),
    path('notifications/mark-all-read/', views.mark_all_notifications_read, name='mark_all_notifications_read'),

    # Notifications API
    path('api/notifications/', views.get_notifications, name='get_notifications'),
    path('api/notifications/<int:notification_id>/read/', views.mark_notification_read, name='mark_notification_read'),

    # Messages API
    path('api/messages/unread-count/', views.get_unread_messages_count, name='get_unread_messages_count'),

    # Exchange Requests
    path('exchange-request/<int:request_id>/', views.exchange_request_detail, name='exchange_request_detail'),
    path('exchange-request/<int:request_id>/<str:action>/', views.exchange_request_action, name='exchange_request_action'),
]
