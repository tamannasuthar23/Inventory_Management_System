from dashboard.models import StoreSetting

def store_settings(request):
    """Inject store settings into every template context globally."""
    user = request.user if hasattr(request, 'user') else None
    store_set = StoreSetting.get_settings(user)
    return {
        'store_set': store_set,
    }
