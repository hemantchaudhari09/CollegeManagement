from django.contrib import admin
from .models import *

@admin.register(SidebarMenu)
class SidebarMenuAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'url_name',
        'icon',
        'order',
        'is_active',
    )

    list_editable = ('order', 'is_active')

    search_fields = ('title', 'url_name')

    fields = (
        'title',
        'url_name',
        'icon',
        'active_urls',
        'order',
        'is_active',
    )
    
admin.site.register(Department)
admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(Enrollment)
admin.site.register(Attendance)

