def profile_picture(request):
    """
    Injects `current_user_pic` into every template context.
    Value is the profile picture URL string if one is uploaded, otherwise None.
    Templates use it to show the picture or fall back to the initial.
    """
    if not request.user.is_authenticated:
        return {'current_user_pic': None}
    try:
        pic = request.user.profile.profile_picture
        return {'current_user_pic': pic.url if pic and pic.name else None}
    except Exception:
        return {'current_user_pic': None}
