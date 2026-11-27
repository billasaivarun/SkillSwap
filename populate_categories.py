import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import Category

categories = [
    {'name': 'Technology', 'icon': '💻', 'description': 'Programming, web dev, software, etc.'},
    {'name': 'Design', 'icon': '🎨', 'description': 'Graphic design, UI/UX, illustration'},
    {'name': 'Languages', 'icon': '🌍', 'description': 'Foreign languages, translation'},
    {'name': 'Music', 'icon': '🎵', 'description': 'Instruments, singing, music theory'},
    {'name': 'Photography', 'icon': '📷', 'description': 'Photo editing, camera skills'},
    {'name': 'Fitness', 'icon': '💪', 'description': 'Yoga, gym, sports, nutrition'},
    {'name': 'Cooking', 'icon': '🍳', 'description': 'Recipes, baking, culinary skills'},
    {'name': 'Writing', 'icon': '✍️', 'description': 'Creative writing, copywriting, blogging'},
    {'name': 'Business', 'icon': '💼', 'description': 'Marketing, finance, entrepreneurship'},
    {'name': 'Arts & Crafts', 'icon': '🎭', 'description': 'Painting, knitting, DIY projects'},
]

for cat_data in categories:
    cat, created = Category.objects.get_or_create(
        name=cat_data['name'],
        defaults={'icon': cat_data['icon'], 'description': cat_data['description']}
    )
    if created:
        print(f"✓ Created category: {cat.name}")
    else:
        print(f"- Category already exists: {cat.name}")

print(f"\nTotal categories: {Category.objects.count()}")
