from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('network/', views.network, name='network'),
    path('skill/<int:pk>/', views.skill_detail, name='skill_detail'),
    path('post/', views.post_skill, name='post_skill'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('learning-hub/', views.learning_hub, name='learning_hub'),
    path('skill/<int:pk>/edit/', views.edit_skill, name='edit_skill'),
    path('skill/<int:pk>/delete/', views.delete_skill, name='delete_skill'),
    path('skill/<int:pk>/toggle/', views.toggle_skill, name='toggle_skill'),
    path('profile/', views.my_profile, name='my_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    
    # Matchmaking
    path('find-matches/', views.find_matches, name='find_matches'),
    path('matches/', views.matches, name='matches'),
    path('skill/<int:skill_id>/request-match/', views.request_match, name='request_match'),
    path('match/<int:match_id>/<str:action>/', views.match_action, name='match_action'),
    
    # User Profiles
    path('user/<str:username>/', views.user_profile, name='user_profile'),
    
    # Messaging
    path('messages/', views.messages_list, name='messages_list'),
    path('messages/<str:username>/', views.conversation, name='conversation'),
    
    # Notifications
    path('api/notifications/', views.get_notifications, name='get_notifications'),
    path('api/notifications/<int:notification_id>/read/', views.mark_notification_read, name='mark_notification_read'),
    path('notifications/', views.all_notifications, name='all_notifications'),
    path('notifications/mark-all-read/', views.mark_all_notifications_read, name='mark_all_notifications_read'),
    
    # Messages API
    path('api/messages/unread-count/', views.get_unread_messages_count, name='get_unread_messages_count'),
    
    # Exchange Requests
    path('exchange-request/<int:request_id>/', views.exchange_request_detail, name='exchange_request_detail'),
    path('exchange-request/<int:request_id>/<str:action>/', views.exchange_request_action, name='exchange_request_action'),
]
