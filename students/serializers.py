from rest_framework import serializers
from .models import (
    Department, Teacher, Student,
    Subject, Attendance, Marks, FeeRecord, Notice
)


class DepartmentSerializer(serializers.ModelSerializer):
    student_count = serializers.SerializerMethodField()
    teacher_count = serializers.SerializerMethodField()

    class Meta:
        model  = Department
        fields = ['id', 'name', 'code', 'description',
                  'student_count', 'teacher_count',
                  'created_at']

    def get_student_count(self, obj):
        return obj.students.filter(status='active').count()

    def get_teacher_count(self, obj):
        return obj.teachers.filter(is_active=True).count()


class TeacherSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(
                        source='department.name',
                        read_only=True)

    class Meta:
        model  = Teacher
        fields = ['id', 'name', 'email', 'phone',
                  'department', 'department_name',
                  'subject', 'joining_date',
                  'salary', 'is_active', 'created_at']


class StudentSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(
                        source='department.name',
                        read_only=True)
    full_name       = serializers.SerializerMethodField()
    attendance_percent = serializers.SerializerMethodField()

    class Meta:
        model  = Student
        fields = ['id', 'student_id', 'first_name',
                  'last_name', 'full_name', 'email',
                  'phone', 'gender', 'date_of_birth',
                  'address', 'department',
                  'department_name', 'year',
                  'enrollment_date', 'status',
                  'attendance_percent', 'created_at']

    def get_full_name(self, obj):
        return obj.full_name()

    def get_attendance_percent(self, obj):
        total = obj.attendances.count()
        if total == 0:
            return 0
        present = obj.attendances.filter(
            status='present').count()
        return round(present / total * 100, 1)


class SubjectSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(
                        source='department.name',
                        read_only=True)
    teacher_name    = serializers.CharField(
                        source='teacher.name',
                        read_only=True)

    class Meta:
        model  = Subject
        fields = ['id', 'name', 'code', 'department',
                  'department_name', 'teacher',
                  'teacher_name', 'credits', 'semester']


class AttendanceSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(
                     source='student.full_name',
                     read_only=True)
    subject_name = serializers.CharField(
                     source='subject.name',
                     read_only=True)

    class Meta:
        model  = Attendance
        fields = ['id', 'student', 'student_name',
                  'subject', 'subject_name',
                  'date', 'status', 'remarks']


class MarksSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(
                     source='student.full_name',
                     read_only=True)
    subject_name = serializers.CharField(
                     source='subject.name',
                     read_only=True)
    percentage   = serializers.SerializerMethodField()
    grade        = serializers.SerializerMethodField()

    class Meta:
        model  = Marks
        fields = ['id', 'student', 'student_name',
                  'subject', 'subject_name',
                  'exam_type', 'marks_obtained',
                  'total_marks', 'percentage',
                  'grade', 'exam_date']

    def get_percentage(self, obj):
        return obj.percentage()

    def get_grade(self, obj):
        return obj.grade()


class FeeRecordSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(
                     source='student.full_name',
                     read_only=True)
    student_id   = serializers.CharField(
                     source='student.student_id',
                     read_only=True)

    class Meta:
        model  = FeeRecord
        fields = ['id', 'student', 'student_name',
                  'student_id', 'amount', 'fee_type',
                  'semester', 'due_date', 'paid_date',
                  'status', 'remarks', 'created_at']


class NoticeSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(
                        source='department.name',
                        read_only=True)

    class Meta:
        model  = Notice
        fields = ['id', 'title', 'content', 'category',
                  'department', 'department_name',
                  'is_active', 'created_at']