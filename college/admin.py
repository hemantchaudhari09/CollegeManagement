from django.contrib import admin
from .models import *

@admin.register(SidebarMenu)
class SidebarMenuAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'url_name',
        'icon',
        'is_active',
        'show_in_quick_access',
        'quick_access_order',
    )

    list_editable = ('is_active','show_in_quick_access','quick_access_order',)

    search_fields = ('title', 'url_name')

    fields = (
        'title',
        'url_name',
        'icon',
        'description',
        'active_urls',
        'order',
        'is_active',
        'show_in_quick_access',
        'quick_access_order',
    )

@admin.register(DashboardSetting)
class DashboardSettingAdmin(admin.ModelAdmin):
    list_display = ('section', 'content_key', 'content_value')
    list_filter = ('section',)
    search_fields = ('content_key', 'content_value')


@admin.register(DashboardStat)
class DashboardStatAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'stat_key',
        'icon',
        'order',
        'is_active',
    )

    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'stat_key')


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = (
        'activity_type',
        'description',
        'status',
        'created_at',
    )
    list_filter = ('activity_type', 'status', 'created_at')
    search_fields = ('activity_type', 'description')
    readonly_fields = ('created_at',)
    
admin.site.register(Department)
admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(Enrollment)
admin.site.register(Attendance)

