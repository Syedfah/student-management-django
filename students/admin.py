from django.contrib import admin
from .models import (
    Department, Teacher, Student,
    Subject, Attendance, Marks, FeeRecord, Notice
)

admin.site.site_header  = 'Student Management System'
admin.site.site_title   = 'SMS Admin'
admin.site.index_title  = 'School Management Dashboard'


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display  = ['name', 'code', 'created_at']
    search_fields = ['name', 'code']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display  = ['name', 'email', 'department',
                     'subject', 'is_active']
    list_filter   = ['department', 'is_active']
    list_editable = ['is_active']
    search_fields = ['name', 'email', 'subject']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display  = ['student_id', 'first_name',
                     'last_name', 'department',
                     'year', 'status']
    list_filter   = ['department', 'year', 'status', 'gender']
    list_editable = ['status']
    search_fields = ['student_id', 'first_name',
                     'last_name', 'email']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display  = ['code', 'name', 'department',
                     'teacher', 'credits', 'semester']
    list_filter   = ['department', 'semester']
    search_fields = ['name', 'code']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display  = ['student', 'subject',
                     'date', 'status']
    list_filter   = ['status', 'date', 'subject']
    list_editable = ['status']
    search_fields = ['student__first_name',
                     'student__student_id']


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display  = ['student', 'subject',
                     'exam_type', 'marks_obtained',
                     'total_marks', 'exam_date']
    list_filter   = ['exam_type', 'subject']
    search_fields = ['student__first_name',
                     'student__student_id']


@admin.register(FeeRecord)
class FeeAdmin(admin.ModelAdmin):
    list_display  = ['student', 'fee_type',
                     'amount', 'semester',
                     'due_date', 'status']
    list_filter   = ['status', 'semester', 'fee_type']
    list_editable = ['status']
    search_fields = ['student__first_name',
                     'student__student_id']


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display  = ['title', 'category',
                     'department', 'is_active',
                     'created_at']
    list_filter   = ['category', 'is_active']
    list_editable = ['is_active']
    search_fields = ['title']
