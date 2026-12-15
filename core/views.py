from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile
from .forms import SignUpForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

def home(request):
    # Always show the landing page (for both logged in and logged out users)
    return render(request, 'core/home.html')

@login_required
def network(request):
    from django.contrib.auth.models import User
    from django.db.models import Q

    teach_filter = request.GET.get('teach', '').strip()
    learn_filter = request.GET.get('learn', '').strip()
    search_query = request.GET.get('search', '').strip()

    # Start with all users except current user and staff
    profiles = Profile.objects.exclude(user=request.user) \
                               .exclude(user__is_superuser=True) \
                               .exclude(user__is_staff=True) \
                               .select_related('user')

    # Only users who have added at least one skill
    profiles = profiles.exclude(teach_skills=[]).exclude(teach_skills=None) \
             | profiles.exclude(learn_skills=[]).exclude(learn_skills=None)

    # Full-text search across username and bio at the DB level
    if search_query:
        profiles = profiles.filter(
            Q(user__username__icontains=search_query) |
            Q(bio__icontains=search_query) |
            Q(teach_skills__icontains=search_query) |
            Q(learn_skills__icontains=search_query)
        )

    # Teach/learn cross-filters (what I teach, they want to learn — and vice versa)
    if teach_filter:
        profiles = profiles.filter(learn_skills__icontains=teach_filter)
    if learn_filter:
        profiles = profiles.filter(teach_skills__icontains=learn_filter)

    # Deduplicate (the OR union above can produce duplicates)
    profiles = profiles.distinct().order_by('user__username')

    # Expose the user objects to the template (consistent with before)
    users = [p.user for p in profiles]

    paginator = Paginator(users, 12)
    page_obj  = paginator.get_page(request.GET.get('page'))

    context = {
        'page_obj':     page_obj,
        'teach_filter': teach_filter,
        'learn_filter': learn_filter,
        'search_query': search_query,
    }
    return render(request, 'core/network.html', context)

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'core/signup.html', {'form': form})

@login_required
def dashboard(request):
    profile = request.user.profile
    teach_skills = profile.teach_skills or []
    learn_skills  = profile.learn_skills  or []
    context = {
        'profile': profile,
        'teach_skills': teach_skills,
        'learn_skills': learn_skills,
        'teach_count': len(teach_skills),
        'learn_count': len(learn_skills),
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def my_profile(request):
    """View user's own profile (read-only)"""
    import json
    profile = request.user.profile
    
    teach_skills = profile.teach_skills if profile.teach_skills else []
    learn_skills = profile.learn_skills if profile.learn_skills else []
    
    context = {
        'profile': profile,
        'user': request.user,
        'teach_skills': json.dumps(teach_skills),
        'learn_skills': json.dumps(learn_skills),
        'view_mode': True,  # Flag to indicate view-only mode
    }
    return render(request, 'core/my_profile.html', context)

@login_required
def edit_profile(request):
    import json
    profile = request.user.profile
    
    if request.method == 'POST':
        bio      = request.POST.get('bio', '').strip()
        location = request.POST.get('location', '').strip()

        if len(location) > 100:
            messages.error(request, 'Location must be 100 characters or fewer.')
            context = {
                'profile': profile,
                'teach_skills': json.dumps(profile.teach_skills or []),
                'learn_skills': json.dumps(profile.learn_skills or []),
            }
            return render(request, 'core/edit_profile.html', context)
        
        # Handle teach skills - stored as JSON array
        teach_skills_json = request.POST.get('teach_skills', '[]')
        try:
            raw_teach = json.loads(teach_skills_json)
        except (json.JSONDecodeError, TypeError):
            raw_teach = []

        # Handle learn skills - stored as JSON array
        learn_skills_json = request.POST.get('learn_skills', '[]')
        try:
            raw_learn = json.loads(learn_skills_json)
        except (json.JSONDecodeError, TypeError):
            raw_learn = []

        # Validate and deduplicate both skill lists
        skill_errors = []

        def validate_skills(raw_list, label):
            seen = []
            cleaned = []
            for skill in raw_list:
                name = skill.strip() if isinstance(skill, str) else ''
                if len(name) < 2:
                    skill_errors.append(
                        f'"{name}" in {label} is too short — skill names must be at least 2 characters.'
                    )
                    continue
                if any(name.lower() == s.lower() for s in seen):
                    skill_errors.append(
                        f'"{name}" appears more than once in {label}. Duplicates are not allowed.'
                    )
                    continue
                seen.append(name)
                cleaned.append(name)
            return cleaned

        teach_skills = validate_skills(raw_teach, 'I Can Teach')
        learn_skills = validate_skills(raw_learn, 'I Want to Learn')

        if skill_errors:
            for error in skill_errors:
                messages.error(request, error)
            # Re-render the form with the data the user submitted so they don't lose their work
            context = {
                'profile': profile,
                'teach_skills': json.dumps(raw_teach),
                'learn_skills': json.dumps(raw_learn),
            }
            return render(request, 'core/edit_profile.html', context)

        profile.bio = bio
        profile.location = location
        profile.teach_skills = teach_skills
        profile.learn_skills = learn_skills

        # Handle profile picture upload
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']

        profile.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('my_profile')
    
    # Get existing skills for display
    teach_skills = profile.teach_skills if profile.teach_skills else []
    learn_skills = profile.learn_skills if profile.learn_skills else []
    
    context = {
        'profile': profile,
        'teach_skills': json.dumps(teach_skills),
        'learn_skills': json.dumps(learn_skills),
    }
    return render(request, 'core/edit_profile.html', context)



# Messaging Views
@login_required
def messages_list(request):
    from .models import Message
    from django.db.models import Q
    from django.contrib.auth.models import User

    sent_ids    = Message.objects.filter(sender=request.user).values_list('receiver', flat=True)
    received_ids = Message.objects.filter(receiver=request.user).values_list('sender', flat=True)
    user_ids = set(sent_ids) | set(received_ids)

    conversations = []
    for user_id in user_ids:
        other_user = User.objects.get(id=user_id)
        last_msg = Message.objects.filter(
            Q(sender=request.user, receiver=other_user) |
            Q(sender=other_user, receiver=request.user)
        ).order_by('-created_at').first()

        unread_count = Message.objects.filter(
            sender=other_user, receiver=request.user, is_read=False
        ).count()

        conversations.append({
            'user': other_user,
            'last_message': last_msg,
            'unread_count': unread_count,
        })

    conversations.sort(key=lambda x: x['last_message'].created_at, reverse=True)
    return render(request, 'core/messages_list.html', {'conversations': conversations})

@login_required
def get_notifications(request):
    """API endpoint to get user notifications"""
    from django.http import JsonResponse
    from .models import Notification
    
    # Exclude message notifications from the dropdown
    notifications = Notification.objects.filter(user=request.user).exclude(notification_type='message')[:10]
    
    data = {
        'notifications': [
            {
                'id': n.id,
                'type': n.notification_type,
                'title': n.title,
                'message': n.message,
                'link': n.link,
                'is_read': n.is_read,
                'created_at': n.created_at.strftime('%d/%m/%Y, %H:%M:%S'),
                'related_user': n.related_user.username if n.related_user else None,
            }
            for n in notifications
        ],
        'unread_count': Notification.objects.filter(user=request.user, is_read=False).exclude(notification_type='message').count()
    }
    
    return JsonResponse(data)

@login_required
def get_unread_messages_count(request):
    """API endpoint to get unread messages count - count of users with unread messages"""
    from django.http import JsonResponse
    from .models import Message
    
    # Count distinct users who have sent unread messages
    unread_senders = Message.objects.filter(
        receiver=request.user, 
        is_read=False
    ).values('sender').distinct().count()
    
    return JsonResponse({'unread_count': unread_senders})

@login_required
def mark_notification_read(request, notification_id):
    """Mark a notification as read"""
    from django.http import JsonResponse
    from .models import Notification
    
    try:
        notification = Notification.objects.get(id=notification_id, user=request.user)
        notification.is_read = True
        notification.save()
        return JsonResponse({'success': True})
    except Notification.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Notification not found'})

@login_required
def all_notifications(request):
    """View all notifications page"""
    from .models import Notification
    
    # Exclude message notifications - they should only appear in messages
    notifications = Notification.objects.filter(user=request.user).exclude(notification_type='message').order_by('-created_at')
    unread_count = notifications.filter(is_read=False).count()
    
    context = {
        'notifications': notifications,
        'unread_count': unread_count,
    }
    return render(request, 'core/notifications.html', context)

@login_required
def mark_all_notifications_read(request):
    """Mark all notifications as read"""
    from .models import Notification
    
    if request.method == 'POST':
        # Only mark non-message notifications as read
        Notification.objects.filter(user=request.user, is_read=False).exclude(notification_type='message').update(is_read=True)
        messages.success(request, 'All notifications marked as read.')
    return redirect('all_notifications')

@login_required
def exchange_request_detail(request, request_id):
    """View and respond to an exchange request"""
    from .models import ExchangeRequest, Notification
    
    exchange_request = get_object_or_404(ExchangeRequest, pk=request_id)
    
    # Only receiver can view and respond
    if exchange_request.receiver != request.user and exchange_request.requester != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('learning_hub')
    
    context = {
        'exchange_request': exchange_request,
    }
    return render(request, 'core/exchange_request_detail.html', context)

@login_required
def exchange_request_action(request, request_id, action):
    """Accept or reject an exchange request"""
    from .models import ExchangeRequest, Notification, Message
    import hashlib
    
    exchange_request = get_object_or_404(ExchangeRequest, pk=request_id)
    
    # Only receiver can accept/reject
    if exchange_request.receiver != request.user:
        messages.error(request, 'Unauthorized action.')
        return redirect('learning_hub')
    
    if exchange_request.status != 'pending':
        messages.info(request, 'This request has already been processed.')
        return redirect('conversation', username=exchange_request.requester.username)
    
    if action == 'accept':
        # Generate meeting link now
        room_identifier = f"{exchange_request.requester.username}-{exchange_request.receiver.username}-{exchange_request.scheduled_date}-{exchange_request.scheduled_time}"
        room_hash = hashlib.md5(room_identifier.encode()).hexdigest()[:12]
        room_name = f"SkillSwap-{room_hash}"
        meet_link = f"https://meet.jit.si/{room_name}"
        
        exchange_request.status = 'accepted'
        exchange_request.meeting_link = meet_link
        exchange_request.save()
        
        # Send message to requester with meeting link
        schedule_message = f"✅ Exchange Request Accepted!\n\n"
        schedule_message += f"📆 Date: {exchange_request.scheduled_date}\n"
        schedule_message += f"🕐 Time: {exchange_request.scheduled_time}\n"
        schedule_message += f"⏱️ Duration: {exchange_request.duration} minutes\n\n"
        schedule_message += f"🎥 Join Meeting: {meet_link}"
        
        Message.objects.create(
            sender=request.user,
            receiver=exchange_request.requester,
            content=schedule_message
        )
        
        # Notify requester
        Notification.objects.create(
            user=exchange_request.requester,
            notification_type='exchange_accepted',
            title='Exchange Request Accepted!',
            message=f'{request.user.username} accepted your exchange request',
            link=meet_link,
            related_user=request.user
        )
        
        messages.success(request, 'Exchange request accepted! Meeting link sent.')
        
    elif action == 'reject':
        exchange_request.status = 'rejected'
        exchange_request.save()
        
        # Send message to requester
        Message.objects.create(
            sender=request.user,
            receiver=exchange_request.requester,
            content=f"❌ Exchange Request Declined\n\nI'm not available at the requested time. Let's chat to find another time that works for both of us!"
        )
        
        # Notify requester
        Notification.objects.create(
            user=exchange_request.requester,
            notification_type='exchange_rejected',
            title='Exchange Request Declined',
            message=f'{request.user.username} is not available at the requested time',
            link=f'/messages/{request.user.username}/',
            related_user=request.user
        )
        
        messages.info(request, 'Exchange request declined. You can continue chatting to find another time.')
    
    return redirect('conversation', username=exchange_request.requester.username)

@login_required
def learning_hub(request):
    """Messages - Skill exchange messaging interface"""
    from django.contrib.auth.models import User
    from django.db.models import Q
    from .models import Message

    sent_ids     = Message.objects.filter(sender=request.user).values_list('receiver', flat=True)
    received_ids = Message.objects.filter(receiver=request.user).values_list('sender', flat=True)
    user_ids = set(sent_ids) | set(received_ids)

    conversations = []
    for user_id in user_ids:
        other_user = User.objects.get(id=user_id)
        last_msg = Message.objects.filter(
            Q(sender=request.user, receiver=other_user) |
            Q(sender=other_user, receiver=request.user)
        ).order_by('-created_at').first()

        unread_count = Message.objects.filter(
            sender=other_user, receiver=request.user, is_read=False
        ).count()

        teach_skills = other_user.profile.teach_skills or []
        learn_skills  = other_user.profile.learn_skills  or []

        conversations.append({
            'user': other_user,
            'last_message': last_msg,
            'unread_count': unread_count,
            'teach_skills': teach_skills,
            'learn_skills': learn_skills,
        })

    conversations.sort(
        key=lambda x: x['last_message'].created_at if x['last_message'] else x['user'].date_joined,
        reverse=True
    )

    paginator = Paginator(conversations, 15)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'core/learning_hub.html', {'page_obj': page_obj})

@login_required
def conversation(request, username):
    from django.contrib.auth.models import User
    from django.db.models import Q
    from .models import Message
    from .forms import MessageForm
    
    other_user = get_object_or_404(User, username=username)
    
    # Mark messages as read
    Message.objects.filter(sender=other_user, receiver=request.user, is_read=False).update(is_read=True)
    
    # Get conversation
    msgs = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).order_by('created_at')
    
    # Get all conversations for sidebar
    sent = Message.objects.filter(sender=request.user).values('receiver').distinct()
    received = Message.objects.filter(receiver=request.user).values('sender').distinct()
    
    user_ids = set()
    for m in sent:
        user_ids.add(m['receiver'])
    for m in received:
        user_ids.add(m['sender'])
    
    conversations = []
    for user_id in user_ids:
        conv_user = User.objects.get(id=user_id)
        last_msg = Message.objects.filter(
            Q(sender=request.user, receiver=conv_user) |
            Q(sender=conv_user, receiver=request.user)
        ).order_by('-created_at').first()
        
        unread_count = Message.objects.filter(
            sender=conv_user, 
            receiver=request.user, 
            is_read=False
        ).count()
        
        # Get skills from profile
        teach_skills = conv_user.profile.teach_skills if conv_user.profile.teach_skills else []
        learn_skills = conv_user.profile.learn_skills if conv_user.profile.learn_skills else []
        
        conversations.append({
            'user': conv_user,
            'last_message': last_msg,
            'unread_count': unread_count,
            'teach_skills': teach_skills,
            'learn_skills': learn_skills,
        })
    
    conversations.sort(key=lambda x: x['last_message'].created_at if x['last_message'] else x['user'].date_joined, reverse=True)
    
    if request.method == 'POST':
        # Check if this is a schedule exchange request
        if 'date' in request.POST and 'time' in request.POST:
            from .models import ExchangeRequest
            from datetime import datetime
            
            message_text = request.POST.get('message', '').strip()
            date = request.POST.get('date')
            time = request.POST.get('time')
            duration = request.POST.get('duration', '30')
            
            # Create exchange request (no meeting link yet)
            exchange_request = ExchangeRequest.objects.create(
                requester=request.user,
                receiver=other_user,
                message=message_text,
                scheduled_date=date,
                scheduled_time=time,
                duration=int(duration),
                status='pending'
            )
            
            # Create notification for the receiver
            from .models import Notification
            Notification.objects.create(
                user=other_user,
                notification_type='exchange_request',
                title='New Exchange Request',
                message=f'{request.user.username} wants to schedule a skill exchange with you on {date} at {time}',
                link=f'/exchange-request/{exchange_request.id}/',
                related_user=request.user
            )
            
            messages.success(request, 'Exchange request sent! Waiting for confirmation.')
            return redirect('conversation', username=username)
        else:
            # Regular message
            content = request.POST.get('content', '').strip()
            if content:
                Message.objects.create(
                    sender=request.user,
                    receiver=other_user,
                    content=content
                )
                # Note: No notification created for regular messages - they appear only in messages
            return redirect('conversation', username=username)
    
    context = {
        'other_user': other_user,
        'messages': msgs,
        'conversations': conversations,
    }
    return render(request, 'core/conversation.html', context)
