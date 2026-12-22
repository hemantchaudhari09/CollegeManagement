from .models import *

def dynamic_sidebar(request):
    menus = SidebarMenu.objects.filter(is_active=True).order_by('order')

    current_url = request.resolver_match.url_name
    current_menu = None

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

        if menu.is_current:
            current_menu = menu

    return {
        'sidebar_menus': menus,
        'current_menu': current_menu,
    }

def dynamic_dashboard(request):
    settings = DashboardSetting.objects.all()
    dashboard_stats = DashboardStat.objects.filter(is_active=True).order_by('order')

    dashboard_content = { item.content_key: item.content_value for item in settings } #Dict Comprehension
    return {
        'dashboard_content': dashboard_content,
        'dashboard_stats': dashboard_stats,
    }