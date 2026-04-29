from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('dashboard/',
         views.dashboard_stats, name='dashboard'),

    # Departments
    path('departments/',
         views.DepartmentListCreateView.as_view(),
         name='departments'),
    path('departments/<int:pk>/',
         views.DepartmentDetailView.as_view(),
         name='department_detail'),

    # Teachers
    path('teachers/',
         views.TeacherListCreateView.as_view(),
         name='teachers'),
    path('teachers/<int:pk>/',
         views.TeacherDetailView.as_view(),
         name='teacher_detail'),

    # Students
    path('students/',
         views.StudentListCreateView.as_view(),
         name='students'),
    path('students/<int:pk>/',
         views.StudentDetailView.as_view(),
         name='student_detail'),
    path('students/report/<str:student_id>/',
         views.student_report, name='student_report'),

    # Subjects
    path('subjects/',
         views.SubjectListCreateView.as_view(),
         name='subjects'),
    path('subjects/<int:pk>/',
         views.SubjectDetailView.as_view(),
         name='subject_detail'),

    # Attendance
    path('attendance/',
         views.AttendanceListCreateView.as_view(),
         name='attendance'),
    path('attendance/<int:pk>/',
         views.AttendanceDetailView.as_view(),
         name='attendance_detail'),

    # Marks
    path('marks/',
         views.MarksListCreateView.as_view(),
         name='marks'),
    path('marks/<int:pk>/',
         views.MarksDetailView.as_view(),
         name='marks_detail'),

    # Fees
    path('fees/',
         views.FeeListCreateView.as_view(),
         name='fees'),
    path('fees/<int:pk>/',
         views.FeeDetailView.as_view(),
         name='fee_detail'),

    # Notices
    path('notices/',
         views.NoticeListCreateView.as_view(),
         name='notices'),
    path('notices/<int:pk>/',
         views.NoticeDetailView.as_view(),
         name='notice_detail'),
]