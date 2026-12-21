from .models import SidebarMenu


def dynamic_sidebar(request):
    menus = SidebarMenu.objects.filter(
        is_active=True
    ).order_by('order')
    
    current_url = request.resolver_match.url_name
    for menu in menus:
        related_urls = [
            url.strip()
            for url in menu.active_urls.split(',')
            if url.strip()
        ]
        menu.is_current = (
            current_url == menu.url_name
            or current_url in related_urls
        )
    return {
        'sidebar_menus': menus
    }