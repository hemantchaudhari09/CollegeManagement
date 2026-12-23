from django.contrib import admin
from .models import *

@admin.register(HeaderContent)
class HeaderContentAdmin(admin.ModelAdmin):

    fieldsets = (
        ("Header Settings", {
            "fields": (
                "page_label",
                "default_title",
                "default_subtitle",
                "date_label",
                "user_role_label",
            )
        }),
    )

    def has_add_permission(self, request):
        return not HeaderContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(FooterContent)
class FooterContentAdmin(admin.ModelAdmin):

    fieldsets = (
        ("Footer Settings", {
            "fields": ("copyright_text",),
        }),
    )

    def has_add_permission(self, request):
        return not FooterContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
    
@admin.register(StudentContent)
class StudentContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Student List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_delete_confirmation",
                "list_record_count_label",
                "list_column_serial",
                "list_column_name",
                "list_column_department",
                "list_column_email",
                "list_column_phone",
                "list_column_gender",
                "list_column_admission_date",
                "list_column_actions",
                "list_empty_heading",
                "list_empty_description",
            ),
            "classes": ("collapse",),
        }),

        ("Add Student Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_department",
                "field_first_name",
                "field_last_name",
                "field_email",
                "field_phone",
                "field_gender",
                "field_date_of_birth",
                "field_admission_date",
                "field_address",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Student Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Student Detail Page", {
            "fields": (
                "detail_browser_title",
                "detail_page_heading",
                "detail_page_description",
                "detail_back_button",
                "detail_id_prefix",
                "detail_personal_section",
                "detail_academic_section",
                "detail_contact_section",
                "detail_student_id",
                "detail_department",
                "detail_email",
                "detail_phone",
                "detail_address",
            ),
            "classes": ("collapse",), 
        }),
    )

    def has_add_permission(self, request):
        return not StudentContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(TeacherContent)
class TeacherContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Teacher List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_record_count_label",
                "list_column_serial",
                "list_column_name",
                "list_column_department",
                "list_column_email",
                "list_column_phone",
                "list_column_qualification",
                "list_column_joining_date",
                "list_column_actions",
                "list_empty_heading",
                "list_empty_description",
                "list_delete_confirmation",
            ),
            "classes": ("collapse",),
        }),

        ("Add Teacher Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_department",
                "field_first_name",
                "field_last_name",
                "field_email",
                "field_phone",
                "field_gender",
                "field_qualification",
                "field_joining_date",
                "field_address",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Teacher Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Teacher Detail Page", {
            "fields": (
                "detail_browser_title",
                "detail_page_heading",
                "detail_page_description",
                "detail_back_button",
                "detail_personal_section",
                "detail_professional_section",
                "detail_contact_section",
                "detail_teacher_id",
                "detail_department",
                "detail_email",
                "detail_phone",
                "detail_address",
            ),
            "classes": ("collapse",),
        }),
    )

    def has_add_permission(self, request):
        return not TeacherContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(DepartmentContent)
class DepartmentContentAdmin(admin.ModelAdmin):

    fieldsets = (

        ("Department List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_record_count_label",
                "list_column_serial",
                "list_column_code",
                "list_column_name",
                "list_column_description",
                "list_column_actions",
                "list_empty_heading",
                "list_empty_description",
                "list_missing_description",
                "list_delete_confirmation",
            ),
            "classes": ("collapse",),
        }),

        ("Add Department Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_department_code",
                "field_department_name",
                "field_description",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Department Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),
    )

    def has_add_permission(self, request):
        return not DepartmentContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(CourseContent)
class CourseContentAdmin(admin.ModelAdmin):

    fieldsets = (

        ("Course List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_record_count_label",
                "list_column_serial",
                "list_column_name",
                "list_column_code",
                "list_column_department",
                "list_column_duration",
                "list_column_fees",
                "list_column_description",
                "list_column_actions",
                "list_empty_heading",
                "list_empty_description",
                "list_delete_confirmation",
            ),
            "classes": ("collapse",),
        }),

        ("Add Course Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_department",
                "field_course_name",
                "field_course_code",
                "field_duration",
                "field_fees",
                "field_description",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Course Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),
        ("Course Detail Page", {
            "fields": (
                "detail_browser_title",
                "detail_breadcrumb_current",
                "detail_header_label",
                "detail_back_button",
                "detail_duration_label",
                "detail_year_singular",
                "detail_year_plural",
                "detail_fees_label",
                "detail_department_label",
                "detail_information_heading",
                "detail_information_description",
                "detail_course_name_label",
                "detail_course_code_label",
                "detail_department_name_label",
                "detail_department_code_label",
                "detail_description_heading",
                "detail_empty_description",
            ),
            "classes": ("collapse",),
        }),
    )
    
    def has_add_permission(self, request):
        return not CourseContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(SubjectContent)
class SubjectContentAdmin(admin.ModelAdmin):

    fieldsets = (
        ("Subject List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_record_count_label",
                "list_column_serial",
                "list_column_course",
                "list_column_teacher",
                "list_column_name",
                "list_column_code",
                "list_column_credits",
                "list_column_actions",
                "list_empty_heading",
                "list_empty_description",
                "list_delete_confirmation",
            ),
            "classes": ("collapse",),
        }),

        ("Add Subject Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_course",
                "field_teacher",
                "field_subject_name",
                "field_subject_code",
                "field_credits",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Subject Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),
    )

    def has_add_permission(self, request):
        return not SubjectContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(EnrollmentContent)
class EnrollmentContentAdmin(admin.ModelAdmin):

    fieldsets = (
        ("Enrollment List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_record_count_label",
                "list_column_serial",
                "list_column_student",
                "list_column_course",
                "list_column_enrollment_date",
                "list_column_academic_year",
                "list_column_actions",
                "list_loading_heading",
                "list_loading_description",
                "list_error_heading",
                "list_error_message",
                "list_empty_heading",
                "list_empty_description",
                "list_delete_confirmation",
                "list_delete_success_message",
                "list_delete_error_message",
            ),
            "classes": ("collapse",),
        }),

        ("Add Enrollment Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_student",
                "field_course",
                "field_enrollment_date",
                "field_academic_year",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Enrollment Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),
    )

    def has_add_permission(self, request):
        return not EnrollmentContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(AttendanceContent)
class AttendanceContentAdmin(admin.ModelAdmin):

    fieldsets = (
        ("Attendance List Page", {
            "fields": (
                "list_browser_title",
                "list_heading",
                "list_description",
                "list_add_button",
                "list_search_placeholder",
                "list_search_button",
                "list_clear_button",
                "list_record_count_label",
                "list_column_serial",
                "list_column_student",
                "list_column_course",
                "list_column_date",
                "list_column_status",
                "list_column_actions",
                "list_status_present",
                "list_status_absent",
                "list_status_late",
                "list_action_edit",
                "list_action_delete",
                "list_empty_heading",
                "list_empty_description",
                "list_delete_confirmation",
            ),
            "classes": ("collapse",),
        }),

        ("Add Attendance Page", {
            "fields": (
                "add_browser_title",
                "add_breadcrumb_dashboard",
                "add_breadcrumb_module",
                "add_breadcrumb_current",
                "add_form_heading",
                "add_form_description",
                "add_submit_button",
            ),
            "classes": ("collapse",),
        }),

        ("Shared Form Fields", {
            "fields": (
                "field_student",
                "field_subject",
                "field_date",
                "field_status",
                "field_remarks",
                "form_cancel_button",
            ),
            "classes": ("collapse",),
        }),

        ("Edit Attendance Page", {
            "fields": (
                "edit_browser_title",
                "edit_breadcrumb_current",
                "edit_form_heading",
                "edit_form_description",
                "edit_submit_button",
            ),
            "classes": ("collapse",),
        }),
        ("Attendance Report Page", {
            "fields": (
                "report_browser_title",
                "report_heading",
                "report_description",
                "report_total_records_label",
                "report_present_label",
                "report_absent_label",
                "report_late_label",
                "report_percentage_heading",
                "report_percentage_description",
            ),
            "classes": ("collapse",),
        }),
    )

    def has_add_permission(self, request):
        return not AttendanceContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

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

