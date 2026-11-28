from django import template
from dashboard.models import StoreSetting

register = template.Library()

@register.simple_tag(takes_context=True)
def get_store_settings(context):
    request = context.get('request')
    user = request.user if request and hasattr(request, 'user') else None
    return StoreSetting.get_settings(user)
