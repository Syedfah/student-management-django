from django.db.models import Q, Avg, Count
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import (
    Department, Teacher, Student,
    Subject, Attendance, Marks, FeeRecord, Notice
)
from .serializers import (
    DepartmentSerializer, TeacherSerializer,
    StudentSerializer, SubjectSerializer,
    AttendanceSerializer, MarksSerializer,
    FeeRecordSerializer, NoticeSerializer,
)


# ── DEPARTMENTS ───────────────────────────────────────
class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset           = Department.objects.all()
    serializer_class   = DepartmentSerializer
    permission_classes = [AllowAny]


class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Department.objects.all()
    serializer_class   = DepartmentSerializer
    permission_classes = [AllowAny]


# ── TEACHERS ──────────────────────────────────────────
class TeacherListCreateView(generics.ListCreateAPIView):
    serializer_class   = TeacherSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs   = Teacher.objects.all()
        dept = self.request.query_params.get('department')
        if dept:
            qs = qs.filter(department__name__icontains=dept)
        return qs


class TeacherDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Teacher.objects.all()
    serializer_class   = TeacherSerializer
    permission_classes = [AllowAny]


# ── STUDENTS ──────────────────────────────────────────
class StudentListCreateView(generics.ListCreateAPIView):
    serializer_class   = StudentSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs     = Student.objects.all()
        dept   = self.request.query_params.get('department')
        status_p = self.request.query_params.get('status')
        year   = self.request.query_params.get('year')
        search = self.request.query_params.get('search')

        if dept:
            qs = qs.filter(department__name__icontains=dept)
        if status_p:
            qs = qs.filter(status=status_p)
        if year:
            qs = qs.filter(year=year)
        if search:
            qs = qs.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)  |
                Q(student_id__icontains=search) |
                Q(email__icontains=search)
            )
        return qs


class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Student.objects.all()
    serializer_class   = StudentSerializer
    permission_classes = [AllowAny]


# ── SUBJECTS ──────────────────────────────────────────
class SubjectListCreateView(generics.ListCreateAPIView):
    queryset           = Subject.objects.all()
    serializer_class   = SubjectSerializer
    permission_classes = [AllowAny]


class SubjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Subject.objects.all()
    serializer_class   = SubjectSerializer
    permission_classes = [AllowAny]


# ── ATTENDANCE ────────────────────────────────────────
class AttendanceListCreateView(generics.ListCreateAPIView):
    serializer_class   = AttendanceSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs      = Attendance.objects.all()
        student = self.request.query_params.get('student')
        subject = self.request.query_params.get('subject')
        date    = self.request.query_params.get('date')
        if student:
            qs = qs.filter(student__student_id=student)
        if subject:
            qs = qs.filter(subject__id=subject)
        if date:
            qs = qs.filter(date=date)
        return qs


class AttendanceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Attendance.objects.all()
    serializer_class   = AttendanceSerializer
    permission_classes = [AllowAny]


# ── MARKS ─────────────────────────────────────────────
class MarksListCreateView(generics.ListCreateAPIView):
    serializer_class   = MarksSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs      = Marks.objects.all()
        student = self.request.query_params.get('student')
        subject = self.request.query_params.get('subject')
        if student:
            qs = qs.filter(student__student_id=student)
        if subject:
            qs = qs.filter(subject__id=subject)
        return qs


class MarksDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Marks.objects.all()
    serializer_class   = MarksSerializer
    permission_classes = [AllowAny]


# ── FEES ──────────────────────────────────────────────
class FeeListCreateView(generics.ListCreateAPIView):
    serializer_class   = FeeRecordSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs     = FeeRecord.objects.all()
        student= self.request.query_params.get('student')
        status_p = self.request.query_params.get('status')
        if student:
            qs = qs.filter(student__student_id=student)
        if status_p:
            qs = qs.filter(status=status_p)
        return qs


class FeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = FeeRecord.objects.all()
    serializer_class   = FeeRecordSerializer
    permission_classes = [AllowAny]


# ── NOTICES ───────────────────────────────────────────
class NoticeListCreateView(generics.ListCreateAPIView):
    serializer_class   = NoticeSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs       = Notice.objects.filter(is_active=True)
        category = self.request.query_params.get('category')
        if category:
            qs = qs.filter(category=category)
        return qs


class NoticeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Notice.objects.all()
    serializer_class   = NoticeSerializer
    permission_classes = [AllowAny]


# ── DASHBOARD STATS ───────────────────────────────────
@api_view(['GET'])
@permission_classes([AllowAny])
def dashboard_stats(request):
    students   = Student.objects.all()
    teachers   = Teacher.objects.all()
    fees       = FeeRecord.objects.all()

    return Response({
        'total_students':    students.count(),
        'active_students':   students.filter(
                               status='active').count(),
        'total_teachers':    teachers.count(),
        'total_departments': Department.objects.count(),
        'total_subjects':    Subject.objects.count(),
        'pending_fees':      fees.filter(
                               status='pending').count(),
        'overdue_fees':      fees.filter(
                               status='overdue').count(),
        'total_fee_collected': sum(
            float(f.amount)
            for f in fees.filter(status='paid')
        ),
        'department_wise':   list(
            Department.objects.annotate(
                count=Count('students')
            ).values('name', 'count')
        ),
    })


# ── STUDENT REPORT ────────────────────────────────────
@api_view(['GET'])
@permission_classes([AllowAny])
def student_report(request, student_id):
    try:
        student = Student.objects.get(student_id=student_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found.'}, status=404)

    marks       = Marks.objects.filter(student=student)
    attendances = Attendance.objects.filter(student=student)
    fees        = FeeRecord.objects.filter(student=student)

    total_att = attendances.count()
    present   = attendances.filter(status='present').count()
    att_pct   = round(present/total_att*100, 1) if total_att else 0

    avg_marks = marks.aggregate(
        avg=Avg('marks_obtained'))['avg'] or 0

    return Response({
        'student':             StudentSerializer(student).data,
        'total_marks_records': marks.count(),
        'average_marks':       round(float(avg_marks), 1),
        'attendance_percent':  att_pct,
        'total_classes':       total_att,
        'classes_attended':    present,
        'fee_paid':            fees.filter(
                                 status='paid').count(),
        'fee_pending':         fees.filter(
                                 status='pending').count(),
        'marks_detail':        MarksSerializer(
                                 marks, many=True).data,
    })