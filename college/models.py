from django.db import models

# ===================== HEADER CONTENT =====================
class HeaderContent(models.Model):

    page_label = models.CharField(
        max_length=100,
        default="OVERVIEW"
    )

    default_title = models.CharField(
        max_length=150,
        default="Dashboard"
    )

    default_subtitle = models.TextField(
        default="Welcome back! Here's what's happening today."
    )

    date_label = models.CharField(
        max_length=100,
        default="Today"
    )

    user_role_label = models.CharField(
        max_length=100,
        default="Administrator"
    )

    class Meta:
        verbose_name = "Header Content"
        verbose_name_plural = "Header Content"

    def __str__(self):
        return "Header Content"

# ===================== FOOTER CONTENT =====================
class FooterContent(models.Model):
    copyright_text = models.CharField(
        max_length=200,
        default="CollegeHub. All rights reserved."
    )

    class Meta:
        verbose_name = "Footer Content"
        verbose_name_plural = "Footer Content"

    def __str__(self):
        return "Footer Content"
# ===================== STUDENT MODULE =====================
class StudentContent(models.Model):
    list_browser_title = models.CharField(
        max_length=150,
        default="Students | CollegeHub",
        verbose_name="Browser Page Title"
    )
    list_heading = models.CharField(
        max_length=150,
        default="Student Information",
        verbose_name="Page Heading"
    )
    list_description = models.TextField(
        default="Manage your college students and their academic details.",
        verbose_name="Page Description"
    )
    list_add_button = models.CharField(
        max_length=100,
        default="Add Student",
        verbose_name="Add Button Text"
    )
    list_search_placeholder = models.CharField(
        max_length=200,
        default="Search student name, email, department...",
        verbose_name="Search Placeholder"
    )
    list_search_button = models.CharField(
        max_length=100,
        default="Search",
        verbose_name="Search Button Text"
    )

    list_clear_button = models.CharField(
        max_length=100,
        default="Clear",
        verbose_name="Clear Search Button Text"
    )

    list_delete_confirmation = models.CharField(
        max_length=200,
        default="Are you sure you want to delete this student?",
        verbose_name="Delete Confirmation Message"
    )
    list_record_count_label = models.CharField(
        max_length=100,
        default="Total Records:",
        verbose_name="Record Count Label"
    )

    list_column_serial = models.CharField(
        max_length=100,
        default="Sr. No",
        verbose_name="Serial Number Column"
    )
    list_column_name = models.CharField(
        max_length=100,
        default="Student Name",
        verbose_name="Student Name Column"
    )
    list_column_department = models.CharField(
        max_length=100,
        default="Department",
        verbose_name="Department Column"
    )
    list_column_email = models.CharField(
        max_length=100,
        default="Email",
        verbose_name="Email Column"
    )
    list_column_phone = models.CharField(
        max_length=100,
        default="Phone",
        verbose_name="Phone Column"
    )
    list_column_gender = models.CharField(
        max_length=100,
        default="Gender",
        verbose_name="Gender Column"
    )
    list_column_admission_date = models.CharField(
        max_length=100,
        default="Admission Date",
        verbose_name="Admission Date Column"
    )
    list_column_actions = models.CharField(
        max_length=100,
        default="Actions",
        verbose_name="Actions Column"
    )

    list_empty_heading = models.CharField(
        max_length=150,
        default="No Students Found",
        verbose_name="Empty State Heading"
    )
    list_empty_description = models.TextField(
        default="You haven't added any students yet.",
        verbose_name="Empty State Description"
    )

    # ==========================================
    # STUDENT ADD PAGE
    # ==========================================

    add_browser_title = models.CharField(
        max_length=150,
        default="Add Student | CollegeHub",
        verbose_name="Browser Page Title"
    )
    add_breadcrumb_dashboard = models.CharField(
        max_length=100,
        default="Dashboard",
        verbose_name="Dashboard Breadcrumb"
    )
    add_breadcrumb_module = models.CharField(
        max_length=100,
        default="Students",
        verbose_name="Module Breadcrumb"
    )
    add_breadcrumb_current = models.CharField(
        max_length=100,
        default="Add Student",
        verbose_name="Current Page Breadcrumb"
    )
    add_form_heading = models.CharField(
        max_length=150,
        default="Student Information",
        verbose_name="Form Heading"
    )
    add_form_description = models.TextField(
        default="Enter the details below to register a new student.",
        verbose_name="Form Description"
    )

    # ==========================================
    # SHARED STUDENT FORM FIELD LABELS
    # Used by Add and Edit pages
    # ==========================================

    field_department = models.CharField(
        max_length=100,
        default="Department",
        verbose_name="Department Field Label"
    )
    field_first_name = models.CharField(
        max_length=100,
        default="First Name",
        verbose_name="First Name Field Label"
    )
    field_last_name = models.CharField(
        max_length=100,
        default="Last Name",
        verbose_name="Last Name Field Label"
    )
    field_email = models.CharField(
        max_length=100,
        default="Email Address",
        verbose_name="Email Field Label"
    )
    field_phone = models.CharField(
        max_length=100,
        default="Phone Number",
        verbose_name="Phone Field Label"
    )
    field_gender = models.CharField(
        max_length=100,
        default="Gender",
        verbose_name="Gender Field Label"
    )
    field_date_of_birth = models.CharField(
        max_length=100,
        default="Date of Birth",
        verbose_name="Date of Birth Field Label"
    )
    field_admission_date = models.CharField(
        max_length=100,
        default="Admission Date",
        verbose_name="Admission Date Field Label"
    )
    field_address = models.CharField(
        max_length=100,
        default="Address",
        verbose_name="Address Field Label"
    )
    form_cancel_button = models.CharField(
        max_length=100,
        default="Cancel",
        verbose_name="Cancel Button Text"
    )

    # ==========================================
    # STUDENT EDIT PAGE
    # ==========================================

    edit_browser_title = models.CharField(
        max_length=150,
        default="Edit Student | CollegeHub",
        verbose_name="Browser Page Title"
    )
    edit_breadcrumb_current = models.CharField(
        max_length=100,
        default="Edit Student",
        verbose_name="Current Page Breadcrumb"
    )
    edit_form_heading = models.CharField(
        max_length=150,
        default="Student Information",
        verbose_name="Form Heading"
    )
    edit_form_description = models.TextField(
        default="Update the student details below.",
        verbose_name="Form Description"
    )
    edit_submit_button = models.CharField(
        max_length=100,
        default="Update Student",
        verbose_name="Update Button Text"
    )
    add_submit_button = models.CharField(
        max_length=100,
        default="Add Student",
        verbose_name="Add Submit Button Text"
    )

    # ==========================================
    # STUDENT DETAIL PAGE
    # ==========================================

    detail_browser_title = models.CharField(
        max_length=150,
        default="Student Details | CollegeHub",
        verbose_name="Browser Page Title"
    )
    detail_page_heading = models.CharField(
        max_length=150,
        default="Student Details",
        verbose_name="Page Heading"
    )
    detail_page_description = models.TextField(
        default="View and manage complete student information.",
        verbose_name="Page Description"
    )
    detail_back_button = models.CharField(
        max_length=100,
        default="Back to Students",
        verbose_name="Back Button Text"
    )
    detail_id_prefix = models.CharField(
        max_length=100,
        default="Student ID:",
        verbose_name="Student ID Prefix"
    )

    detail_personal_section = models.CharField(
        max_length=150,
        default="Personal Information",
        verbose_name="Personal Information Section"
    )
    detail_academic_section = models.CharField(
        max_length=150,
        default="Academic Information",
        verbose_name="Academic Information Section"
    )
    detail_contact_section = models.CharField(
        max_length=150,
        default="Contact Information",
        verbose_name="Contact Information Section"
    )

    detail_student_id = models.CharField(
        max_length=100,
        default="Student ID",
        verbose_name="Student ID Label"
    )
    detail_department = models.CharField(
        max_length=100,
        default="Department",
        verbose_name="Department Label"
    )
    detail_email = models.CharField(
        max_length=100,
        default="Email Address",
        verbose_name="Email Address Label"
    )
    detail_phone = models.CharField(
        max_length=100,
        default="Phone Number",
        verbose_name="Phone Number Label"
    )
    detail_address = models.CharField(
        max_length=100,
        default="Residential Address",
        verbose_name="Residential Address Label"
    )

    class Meta:
        verbose_name = "Student Content"
        verbose_name_plural = "Student Content"

    def __str__(self):
        return "Student Content"

# ===================== TEACHER MODULE =====================
class TeacherContent(models.Model):
    # TEACHER LIST PAGE
    list_browser_title = models.CharField(max_length=150, default="Teacher List | CollegeHub")
    list_heading = models.CharField(max_length=150, default="Teacher Information")
    list_description = models.TextField(default="Manage your college teaching staff.")
    list_add_button = models.CharField(max_length=100, default="Add Teacher")
    list_search_placeholder = models.CharField(max_length=200, default="Search teacher name, email, department...")
    list_search_button = models.CharField(max_length=100, default="Search")
    list_clear_button = models.CharField(max_length=100, default="Clear")
    list_record_count_label = models.CharField(max_length=100, default="Total Records:")

    list_column_serial = models.CharField(max_length=100, default="Sr. No")
    list_column_name = models.CharField(max_length=100, default="Teacher Name")
    list_column_department = models.CharField(max_length=100, default="Department")
    list_column_email = models.CharField(max_length=100, default="Email")
    list_column_phone = models.CharField(max_length=100, default="Phone")
    list_column_qualification = models.CharField(max_length=100, default="Qualification")
    list_column_joining_date = models.CharField(max_length=100, default="Joining Date")
    list_column_actions = models.CharField(max_length=100, default="Actions")

    list_empty_heading = models.CharField(max_length=150, default="No Teachers Found")
    list_empty_description = models.TextField(default="You haven't added any teachers yet.")
    list_delete_confirmation = models.CharField(
        max_length=200,
        default="Are you sure you want to delete this teacher?"
    )

    # ADD TEACHER PAGE
    add_browser_title = models.CharField(max_length=150, default="Add Teacher | CollegeHub")
    add_breadcrumb_dashboard = models.CharField(max_length=100, default="Dashboard")
    add_breadcrumb_module = models.CharField(max_length=100, default="Teachers")
    add_breadcrumb_current = models.CharField(max_length=100, default="Add Teacher")
    add_form_heading = models.CharField(max_length=150, default="Teacher Information")
    add_form_description = models.TextField(default="Enter the details below to register a new teacher.")
    add_submit_button = models.CharField(max_length=100, default="Add Teacher")

    # SHARED FORM FIELD LABELS
    field_department = models.CharField(max_length=100, default="Department")
    field_first_name = models.CharField(max_length=100, default="First Name")
    field_last_name = models.CharField(max_length=100, default="Last Name")
    field_email = models.CharField(max_length=100, default="Email Address")
    field_phone = models.CharField(max_length=100, default="Phone Number")
    field_gender = models.CharField(max_length=100, default="Gender")
    field_qualification = models.CharField(max_length=100, default="Qualification")
    field_joining_date = models.CharField(max_length=100, default="Joining Date")
    field_address = models.CharField(max_length=100, default="Address")
    form_cancel_button = models.CharField(max_length=100, default="Cancel")

    # EDIT TEACHER PAGE
    edit_browser_title = models.CharField(max_length=150, default="Edit Teacher | CollegeHub")
    edit_breadcrumb_current = models.CharField(max_length=100, default="Edit Teacher")
    edit_form_heading = models.CharField(max_length=150, default="Teacher Information")
    edit_form_description = models.TextField(default="Update the teacher details below.")
    edit_submit_button = models.CharField(max_length=100, default="Update Teacher")

    # TEACHER DETAIL PAGE
    detail_browser_title = models.CharField(max_length=150, default="Teacher Details | CollegeHub")
    detail_page_heading = models.CharField(max_length=150, default="Teacher Details")
    detail_page_description = models.TextField(default="View complete teacher information.")
    detail_back_button = models.CharField(max_length=100, default="Back to Teachers")
    detail_personal_section = models.CharField(max_length=150, default="Personal Information")
    detail_professional_section = models.CharField(max_length=150, default="Professional Information")
    detail_contact_section = models.CharField(max_length=150, default="Contact Information")

    detail_teacher_id = models.CharField(max_length=100, default="Teacher ID")
    detail_department = models.CharField(max_length=100, default="Department")
    detail_email = models.CharField(max_length=100, default="Email Address")
    detail_phone = models.CharField(max_length=100, default="Phone Number")
    detail_address = models.CharField(max_length=100, default="Residential Address")

    class Meta:
        verbose_name = "Teacher Content"
        verbose_name_plural = "Teacher Content"

    def __str__(self):
        return "Teacher Content"

# ===================== DEPARTMENT MODULE =====================
class DepartmentContent(models.Model):
    # DEPARTMENT LIST PAGE
    list_browser_title = models.CharField(
        max_length=150,
        default="Department List | CollegeHub"
    )
    list_heading = models.CharField(
        max_length=150,
        default="Department Information"
    )
    list_description = models.TextField(
        default="Manage your college academic departments."
    )
    list_add_button = models.CharField(
        max_length=100,
        default="Add Department"
    )
    list_search_placeholder = models.CharField(
        max_length=200,
        default="Search department name, code..."
    )
    list_search_button = models.CharField(max_length=100, default="Search")
    list_clear_button = models.CharField(max_length=100, default="Clear")
    list_record_count_label = models.CharField(
        max_length=100,
        default="Total Records:"
    )

    list_column_serial = models.CharField(max_length=100, default="Sr. No")
    list_column_code = models.CharField(max_length=100, default="Department Code")
    list_column_name = models.CharField(max_length=100, default="Department Name")
    list_column_description = models.CharField(max_length=100, default="Description")
    list_column_actions = models.CharField(max_length=100, default="Actions")

    list_empty_heading = models.CharField(
        max_length=150,
        default="No Departments Found"
    )
    list_empty_description = models.TextField(
        default="You haven't created any departments yet."
    )
    list_missing_description = models.CharField(
        max_length=150,
        default="No description available"
    )
    list_delete_confirmation = models.CharField(
        max_length=200,
        default="Are you sure you want to delete this department?"
    )

    # ADD DEPARTMENT PAGE
    add_browser_title = models.CharField(
        max_length=150,
        default="Add Department | CollegeHub"
    )
    add_breadcrumb_dashboard = models.CharField(max_length=100, default="Dashboard")
    add_breadcrumb_module = models.CharField(max_length=100, default="Departments")
    add_breadcrumb_current = models.CharField(max_length=100, default="Add Department")
    add_form_heading = models.CharField(
        max_length=150,
        default="Department Information"
    )
    add_form_description = models.TextField(
        default="Enter the details below to add a new department."
    )
    add_submit_button = models.CharField(max_length=100, default="Add Department")

    # SHARED FORM FIELD LABELS
    field_department_code = models.CharField(
        max_length=100,
        default="Department Code"
    )
    field_department_name = models.CharField(
        max_length=100,
        default="Department Name"
    )
    field_description = models.CharField(
        max_length=100,
        default="Description"
    )
    form_cancel_button = models.CharField(max_length=100, default="Cancel")

    # EDIT DEPARTMENT PAGE
    edit_browser_title = models.CharField(
        max_length=150,
        default="Edit Department | CollegeHub"
    )
    edit_breadcrumb_current = models.CharField(
        max_length=100,
        default="Edit Department"
    )
    edit_form_heading = models.CharField(
        max_length=150,
        default="Department Information"
    )
    edit_form_description = models.TextField(
        default="Update the department details below."
    )
    edit_submit_button = models.CharField(
        max_length=100,
        default="Update Department"
    )

    class Meta:
        verbose_name = "Department Content"
        verbose_name_plural = "Department Content"

    def __str__(self):
        return "Department Content"
    
# ===================== COURSE MODULE =====================
class CourseContent(models.Model):

    # COURSE LIST PAGE
    list_browser_title = models.CharField(
        max_length=150, default="Course List | CollegeHub"
    )
    list_heading = models.CharField(
        max_length=150, default="Course Information"
    )
    list_description = models.TextField(
        default="Manage your college courses and their academic details."
    )
    list_add_button = models.CharField(
        max_length=100, default="Add Course"
    )
    list_search_placeholder = models.CharField(
        max_length=200, default="Search course name, code, department..."
    )
    list_search_button = models.CharField(max_length=100, default="Search")
    list_clear_button = models.CharField(max_length=100, default="Clear")
    list_record_count_label = models.CharField(
        max_length=100, default="Total Records:"
    )

    list_column_serial = models.CharField(max_length=100, default="Sr. No")
    list_column_name = models.CharField(max_length=100, default="Course Name")
    list_column_code = models.CharField(max_length=100, default="Course Code")
    list_column_department = models.CharField(max_length=100, default="Department")
    list_column_duration = models.CharField(max_length=100, default="Duration (Years)")
    list_column_fees = models.CharField(max_length=100, default="Fees")
    list_column_description = models.CharField(max_length=100, default="Description")
    list_column_actions = models.CharField(max_length=100, default="Actions")

    list_empty_heading = models.CharField(
        max_length=150, default="No Courses Found"
    )
    list_empty_description = models.TextField(
        default="You haven't added any courses yet."
    )
    list_delete_confirmation = models.CharField(
        max_length=200,
        default="Are you sure you want to delete this course?"
    )

    # ADD COURSE PAGE
    add_browser_title = models.CharField(
        max_length=150, default="Add Course | CollegeHub"
    )
    add_breadcrumb_dashboard = models.CharField(
        max_length=100, default="Dashboard"
    )
    add_breadcrumb_module = models.CharField(
        max_length=100, default="Courses"
    )
    add_breadcrumb_current = models.CharField(
        max_length=100, default="Add Course"
    )
    add_form_heading = models.CharField(
        max_length=150, default="Course Information"
    )
    add_form_description = models.TextField(
        default="Enter the details below to add a new course."
    )
    add_submit_button = models.CharField(
        max_length=100, default="Add Course"
    )

    # SHARED FORM FIELD LABELS
    field_department = models.CharField(max_length=100, default="Department")
    field_course_name = models.CharField(max_length=100, default="Course Name")
    field_course_code = models.CharField(max_length=100, default="Course Code")
    field_duration = models.CharField(max_length=100, default="Duration (Years)")
    field_fees = models.CharField(max_length=100, default="Course Fees")
    field_description = models.CharField(max_length=100, default="Description")
    form_cancel_button = models.CharField(max_length=100, default="Cancel")

    # EDIT COURSE PAGE
    edit_browser_title = models.CharField(
        max_length=150, default="Edit Course | CollegeHub"
    )
    edit_breadcrumb_current = models.CharField(
        max_length=100, default="Edit Course"
    )
    edit_form_heading = models.CharField(
        max_length=150, default="Course Information"
    )
    edit_form_description = models.TextField(
        default="Update the course details below."
    )
    edit_submit_button = models.CharField(
        max_length=100, default="Update Course"
    )

    # COURSE DETAIL PAGE
    detail_browser_title = models.CharField(
        max_length=150, default="Course Details | CollegeHub"
    )
    detail_breadcrumb_current = models.CharField(
        max_length=100, default="Course Details"
    )
    detail_header_label = models.CharField(
        max_length=100, default="COURSE INFORMATION"
    )
    detail_back_button = models.CharField(
        max_length=100, default="Back to Courses"
    )

    detail_duration_label = models.CharField(
        max_length=100, default="Course Duration"
    )
    detail_year_singular = models.CharField(
        max_length=50, default="Year"
    )
    detail_year_plural = models.CharField(
        max_length=50, default="Years"
    )
    detail_fees_label = models.CharField(
        max_length=100, default="Course Fees"
    )
    detail_department_label = models.CharField(
        max_length=100, default="Department"
    )

    detail_information_heading = models.CharField(
        max_length=150, default="Course Information"
    )
    detail_information_description = models.TextField(
        default="General details and academic information about this course."
    )

    detail_course_name_label = models.CharField(
        max_length=100, default="Course Name"
    )
    detail_course_code_label = models.CharField(
        max_length=100, default="Course Code"
    )
    detail_department_name_label = models.CharField(
        max_length=100, default="Department Name"
    )
    detail_department_code_label = models.CharField(
        max_length=100, default="Department Code"
    )
    detail_description_heading = models.CharField(
        max_length=150, default="Course Description"
    )
    detail_empty_description = models.CharField(
        max_length=150, default="No course description available."
    )

    class Meta:
        verbose_name = "Course Content"
        verbose_name_plural = "Course Content"

    def __str__(self):
        return "Course Content"

# ===================== SUBJECT MODULE =====================
class SubjectContent(models.Model):

    # SUBJECT LIST PAGE
    list_browser_title = models.CharField(
        max_length=150, default="Subject List | CollegeHub"
    )
    list_heading = models.CharField(
        max_length=150, default="Subject Information"
    )
    list_description = models.TextField(
        default="Manage your college subjects and academic details."
    )
    list_add_button = models.CharField(
        max_length=100, default="Add Subject"
    )
    list_search_placeholder = models.CharField(
        max_length=200, default="Search subject name, code, course..."
    )
    list_search_button = models.CharField(max_length=100, default="Search")
    list_clear_button = models.CharField(max_length=100, default="Clear")
    list_record_count_label = models.CharField(
        max_length=100, default="Total Records:"
    )

    list_column_serial = models.CharField(max_length=100, default="Sr. No")
    list_column_course = models.CharField(max_length=100, default="Course Name")
    list_column_teacher = models.CharField(max_length=100, default="Teacher Name")
    list_column_name = models.CharField(max_length=100, default="Subject Name")
    list_column_code = models.CharField(max_length=100, default="Subject Code")
    list_column_credits = models.CharField(max_length=100, default="Credits")
    list_column_actions = models.CharField(max_length=100, default="Actions")

    list_empty_heading = models.CharField(
        max_length=150, default="No Subjects Found"
    )
    list_empty_description = models.TextField(
        default="You haven't added any subjects yet."
    )
    list_delete_confirmation = models.CharField(
        max_length=200,
        default="Are you sure you want to delete this subject?"
    )

    # ADD SUBJECT PAGE
    add_browser_title = models.CharField(
        max_length=150, default="Add Subject | CollegeHub"
    )
    add_breadcrumb_dashboard = models.CharField(
        max_length=100, default="Dashboard"
    )
    add_breadcrumb_module = models.CharField(
        max_length=100, default="Subjects"
    )
    add_breadcrumb_current = models.CharField(
        max_length=100, default="Add Subject"
    )
    add_form_heading = models.CharField(
        max_length=150, default="Subject Information"
    )
    add_form_description = models.TextField(
        default="Enter the details below to add a new subject."
    )
    add_submit_button = models.CharField(
        max_length=100, default="Add Subject"
    )

    # SHARED FORM FIELD LABELS
    field_course = models.CharField(max_length=100, default="Course")
    field_teacher = models.CharField(max_length=100, default="Teacher")
    field_subject_name = models.CharField(max_length=100, default="Subject Name")
    field_subject_code = models.CharField(max_length=100, default="Subject Code")
    field_credits = models.CharField(max_length=100, default="Credits")
    form_cancel_button = models.CharField(max_length=100, default="Cancel")

    # EDIT SUBJECT PAGE
    edit_browser_title = models.CharField(
        max_length=150, default="Edit Subject | CollegeHub"
    )
    edit_breadcrumb_current = models.CharField(
        max_length=100, default="Edit Subject"
    )
    edit_form_heading = models.CharField(
        max_length=150, default="Subject Information"
    )
    edit_form_description = models.TextField(
        default="Update the subject details below."
    )
    edit_submit_button = models.CharField(
        max_length=100, default="Update Subject"
    )

    class Meta:
        verbose_name = "Subject Content"
        verbose_name_plural = "Subject Content"

    def __str__(self):
        return "Subject Content"
 
# ===================== ENROLLMENT MODULE =====================
class EnrollmentContent(models.Model):
    # ENROLLMENT LIST PAGE
    list_browser_title = models.CharField(max_length=150, default="Enrollment List | CollegeHub")
    list_heading = models.CharField(max_length=150, default="Enrollment Information")
    list_description = models.TextField(default="Manage student course enrollments and academic details.")
    list_add_button = models.CharField(max_length=100, default="Add Enrollment")

    list_search_placeholder = models.CharField(max_length=200, default="Search student, course, academic year...")
    list_search_button = models.CharField(max_length=100, default="Search")
    list_clear_button = models.CharField(max_length=100, default="Clear")
    list_record_count_label = models.CharField(max_length=100, default="Total Records:")

    list_column_serial = models.CharField(max_length=100, default="Sr. No")
    list_column_student = models.CharField(max_length=100, default="Student")
    list_column_course = models.CharField(max_length=100, default="Course")
    list_column_enrollment_date = models.CharField(max_length=100, default="Enrollment Date")
    list_column_academic_year = models.CharField(max_length=100, default="Academic Year")
    list_column_actions = models.CharField(max_length=100, default="Actions")

    list_loading_heading = models.CharField(max_length=150, default="Loading Enrollments")
    list_loading_description = models.TextField(default="Please wait while enrollment records are loading.")
    list_error_heading = models.CharField(max_length=150, default="Unable to Load Enrollments")
    list_error_message = models.TextField(default="Something went wrong while loading enrollment records.")
    list_empty_heading = models.CharField(max_length=150, default="No Enrollments Found")
    list_empty_description = models.TextField(default="No enrollment records are available yet.")

    list_delete_confirmation = models.CharField(max_length=200, default="Are you sure you want to delete this enrollment?")
    list_delete_success_message = models.CharField(max_length=200, default="Enrollment deleted successfully.")
    list_delete_error_message = models.CharField(max_length=200, default="Unable to delete enrollment. Please try again.")

    # ADD ENROLLMENT PAGE
    add_browser_title = models.CharField(max_length=150, default="Add Enrollment | CollegeHub")
    add_breadcrumb_dashboard = models.CharField(max_length=100, default="Dashboard")
    add_breadcrumb_module = models.CharField(max_length=100, default="Enrollments")
    add_breadcrumb_current = models.CharField(max_length=100, default="Add Enrollment")
    add_form_heading = models.CharField(max_length=150, default="Enrollment Information")
    add_form_description = models.TextField(default="Enter the details below to register a new enrollment.")
    add_submit_button = models.CharField(max_length=100, default="Add Enrollment")

    # SHARED FORM FIELD LABELS
    field_student = models.CharField(max_length=100, default="Student")
    field_course = models.CharField(max_length=100, default="Course")
    field_enrollment_date = models.CharField(max_length=100, default="Enrollment Date")
    field_academic_year = models.CharField(max_length=100, default="Academic Year")
    form_cancel_button = models.CharField(max_length=100, default="Cancel")

    # EDIT ENROLLMENT PAGE
    edit_browser_title = models.CharField(max_length=150, default="Edit Enrollment | CollegeHub")
    edit_breadcrumb_current = models.CharField(max_length=100, default="Edit Enrollment")
    edit_form_heading = models.CharField(max_length=150, default="Enrollment Information")
    edit_form_description = models.TextField(default="Update the enrollment details below.")
    edit_submit_button = models.CharField(max_length=100, default="Update Enrollment")

    class Meta:
        verbose_name = "Enrollment Content"
        verbose_name_plural = "Enrollment Content"

    def __str__(self):
        return "Enrollment Content"

# ===================== ATTENDANCE MODULE =====================
class AttendanceContent(models.Model):
    # ATTENDANCE LIST PAGE
    list_browser_title = models.CharField(max_length=150, default="Attendance | CollegeHub")
    list_heading = models.CharField(max_length=150, default="Attendance Information")
    list_description = models.TextField(default="Manage and monitor student attendance records.")
    list_add_button = models.CharField(max_length=100, default="Add Attendance")
    
    list_search_placeholder = models.CharField(max_length=200, default="Search student, course, date...")
    list_search_button = models.CharField(max_length=100, default="Search")
    list_clear_button = models.CharField(max_length=100, default="Clear")
    list_record_count_label = models.CharField(max_length=100, default="Total Records:")

    list_column_serial = models.CharField(max_length=100, default="Sr. No")
    list_column_student = models.CharField(max_length=100, default="Student")
    list_column_course = models.CharField(max_length=100, default="Course")
    list_column_date = models.CharField(max_length=100, default="Date")
    list_column_status = models.CharField(max_length=100, default="Status")
    list_column_actions = models.CharField(max_length=100, default="Actions")

    list_empty_heading = models.CharField(max_length=150, default="No Attendance Records Found")
    list_empty_description = models.TextField(default="No attendance records are available yet.")
    list_delete_confirmation = models.CharField(max_length=200, default="Are you sure you want to delete this attendance record?")

    # ADD ATTENDANCE PAGE
    add_browser_title = models.CharField(max_length=150, default="Add Attendance | CollegeHub")
    add_breadcrumb_dashboard = models.CharField(max_length=100, default="Dashboard")
    add_breadcrumb_module = models.CharField(max_length=100, default="Attendance")
    add_breadcrumb_current = models.CharField(max_length=100, default="Add Attendance")
    add_form_heading = models.CharField(max_length=150, default="Attendance Information")
    add_form_description = models.TextField(default="Enter the details below to record student attendance.")
    add_submit_button = models.CharField(max_length=100, default="Add Attendance")

    # SHARED FORM FIELD LABELS
    field_student = models.CharField(max_length=100, default="Student")
    field_subject = models.CharField(max_length=100, default="Select Subject")
    field_date = models.CharField(max_length=100, default="Attendance Date")
    field_status = models.CharField(max_length=100, default="Attendance Status")
    field_remarks = models.CharField(max_length=100, default="Remarks")
    form_cancel_button = models.CharField(max_length=100, default="Cancel")

    # EDIT ATTENDANCE PAGE
    edit_browser_title = models.CharField(max_length=150, default="Edit Attendance | CollegeHub")
    edit_breadcrumb_current = models.CharField(max_length=100, default="Edit Attendance")
    edit_form_heading = models.CharField(max_length=150, default="Attendance Information")
    edit_form_description = models.TextField(default="Update the attendance details below.")
    edit_submit_button = models.CharField(max_length=100, default="Update Attendance")

    # ATTENDANCE LIST EXTRA LABELS
    list_status_present = models.CharField(max_length=100, default="Present")
    list_status_absent = models.CharField(max_length=100, default="Absent")
    list_status_late = models.CharField(max_length=100, default="Late")
    list_action_edit = models.CharField(max_length=100, default="Edit Attendance")
    list_action_delete = models.CharField(max_length=100, default="Delete Attendance")
    
    # ATTENDANCE REPORT PAGE
    report_browser_title = models.CharField(
        max_length=150,
        default="Attendance Report | CollegeHub"
    )
    report_heading = models.CharField(
        max_length=150,
        default="Attendance Reports"
    )
    report_description = models.TextField(
        default="Monitor overall student attendance performance."
    )

    report_total_records_label = models.CharField(
        max_length=100,
        default="Total Records"
    )
    report_present_label = models.CharField(
        max_length=100,
        default="Present"
    )
    report_absent_label = models.CharField(
        max_length=100,
        default="Absent"
    )
    report_late_label = models.CharField(
        max_length=100,
        default="Late"
    )

    report_percentage_heading = models.CharField(
        max_length=150,
        default="Overall Attendance Percentage"
    )
    report_percentage_description = models.TextField(
        default="Percentage of attendance records marked present."
    )

    class Meta:
        verbose_name = "Attendance Content"
        verbose_name_plural = "Attendance Content"

    def __str__(self):
        return "Attendance Content"


# ---------------------- Dynamic Templates Model ----------------------
class DashboardSetting(models.Model):
    section = models.CharField(max_length=100)
    content_key = models.CharField(max_length=100, unique=True)
    content_value = models.TextField()

    class Meta:
        verbose_name = "Dashboard Setting"
        verbose_name_plural = "Dashboard Settings"

    def __str__(self):
        return self.section + " - " + self.content_key

class DashboardStat(models.Model):
    title = models.CharField(max_length=100)
    stat_key = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=200)
    icon = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
    
class SidebarMenu(models.Model):
    title = models.CharField(max_length=100)
    url_name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    description = models.CharField(max_length=200,blank=True)
    show_in_quick_access = models.BooleanField(default=False)
    quick_access_order = models.PositiveIntegerField(default=0)
    active_urls = models.TextField( blank=True, help_text="Enter related URL names separated by commas.")
    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

# ---------------------- Feature Model ----------------------
class Department(models.Model):
    department_name = models.CharField(max_length=100)
    department_code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.department_code} - {self.department_name}"


class Teacher(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='teachers')

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    qualification = models.CharField(max_length=100)
    joining_date = models.DateField()

    def __str__(self): 
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    GENDER_CHOICE = [
        ('Male', 'male'),
        ('Female', 'female'),
        ('Other', 'other')
    ]   

    department = models.ForeignKey(Department, on_delete= models.PROTECT, related_name = "students")

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICE)
    date_of_birth = models.DateField()
    admission_date = models.DateField()
    address = models.TextField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Course(models.Model):
    department = models.ForeignKey(Department,on_delete=models.CASCADE,related_name='courses')

    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20, unique=True)
    duration_years = models.PositiveIntegerField()
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.course_name

class Subject(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='subjects')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='subjects')

    subject_name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=20, unique=True)
    credits = models.PositiveIntegerField()

    def __str__(self):
        return self.subject_name

class Enrollment(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name='enrollments')
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='enrollments')

    enrollment_date = models.DateField()
    academic_year = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                name='unique_student_course'
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.course}"

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='attendance_records')
    attendance_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'subject', 'attendance_date'],
                name='unique_student_subject_attendance_date'
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.status}"
    
class ActivityLog(models.Model):
    STATUS_CHOICES = [
        ('Completed', 'Completed'),
        ('Pending', 'Pending'),
        ('Failed', 'Failed'),
    ]
    activity_type = models.CharField(max_length=100)
    description = models.CharField(max_length=255)

    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='Completed'    )
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.activity_type