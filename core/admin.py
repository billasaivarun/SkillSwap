from django.contrib import admin
from .models import Profile, Skill, Category, SkillWanted, Match, Message, Session, Review

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'location', 'created_at')
    search_fields = ('user__username', 'location')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')
    search_fields = ('name',)

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'category', 'level', 'mode', 'is_active', 'created_at')
    list_filter = ('is_active', 'level', 'mode', 'category', 'created_at')
    search_fields = ('title', 'description', 'owner__username')

@admin.register(SkillWanted)
class SkillWantedAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'category', 'level_needed', 'created_at')
    list_filter = ('level_needed', 'category', 'created_at')
    search_fields = ('title', 'user__username')

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('user1', 'user2', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user1__username', 'user2__username')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('sender__username', 'receiver__username', 'content')

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('match', 'scheduled_date', 'duration', 'status')
    list_filter = ('status', 'scheduled_date')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('reviewer', 'reviewed', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('reviewer__username', 'reviewed__username')
