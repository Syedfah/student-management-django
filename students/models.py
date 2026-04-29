from django.db import models


class Department(models.Model):
    name        = models.CharField(max_length=100, unique=True)
    code        = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name        = models.CharField(max_length=100)
    email       = models.EmailField(unique=True)
    phone       = models.CharField(max_length=15)
    department  = models.ForeignKey(
                    Department, on_delete=models.CASCADE,
                    related_name='teachers')
    subject     = models.CharField(max_length=100)
    joining_date= models.DateField()
    salary      = models.DecimalField(
                    max_digits=10, decimal_places=2,
                    default=0)
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.subject}"


class Student(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    STATUS_CHOICES = [
        ('active',    'Active'),
        ('inactive',  'Inactive'),
        ('graduated', 'Graduated'),
        ('suspended', 'Suspended'),
    ]

    student_id   = models.CharField(
                     max_length=20, unique=True)
    first_name   = models.CharField(max_length=50)
    last_name    = models.CharField(max_length=50)
    email        = models.EmailField(unique=True)
    phone        = models.CharField(max_length=15)
    gender       = models.CharField(
                     max_length=1, choices=GENDER_CHOICES)
    date_of_birth= models.DateField()
    address      = models.TextField()
    department   = models.ForeignKey(
                     Department, on_delete=models.CASCADE,
                     related_name='students')
    year         = models.IntegerField(default=1)
    enrollment_date = models.DateField()
    status       = models.CharField(
                     max_length=20,
                     choices=STATUS_CHOICES,
                     default='active')
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['student_id']

    def __str__(self):
        return f"{self.student_id} — {self.first_name} {self.last_name}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Subject(models.Model):
    name        = models.CharField(max_length=100)
    code        = models.CharField(max_length=10, unique=True)
    department  = models.ForeignKey(
                    Department, on_delete=models.CASCADE,
                    related_name='subjects')
    teacher     = models.ForeignKey(
                    Teacher, on_delete=models.SET_NULL,
                    null=True, related_name='subjects')
    credits     = models.IntegerField(default=3)
    semester    = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.code} — {self.name}"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent',  'Absent'),
        ('late',    'Late'),
        ('excused', 'Excused'),
    ]

    student = models.ForeignKey(
                Student, on_delete=models.CASCADE,
                related_name='attendances')
    subject = models.ForeignKey(
                Subject, on_delete=models.CASCADE,
                related_name='attendances')
    date    = models.DateField()
    status  = models.CharField(
                max_length=10,
                choices=STATUS_CHOICES,
                default='present')
    remarks = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ('student', 'subject', 'date')
        ordering = ['-date']

    def __str__(self):
        return (f"{self.student.full_name()} — "
                f"{self.subject.name} — "
                f"{self.date} — {self.status}")


class Marks(models.Model):
    EXAM_CHOICES = [
        ('internal1', 'Internal 1'),
        ('internal2', 'Internal 2'),
        ('midterm',   'Midterm'),
        ('final',     'Final Exam'),
        ('assignment','Assignment'),
        ('practical', 'Practical'),
    ]

    student   = models.ForeignKey(
                  Student, on_delete=models.CASCADE,
                  related_name='marks')
    subject   = models.ForeignKey(
                  Subject, on_delete=models.CASCADE,
                  related_name='marks')
    exam_type = models.CharField(
                  max_length=20, choices=EXAM_CHOICES)
    marks_obtained = models.DecimalField(
                       max_digits=5, decimal_places=2)
    total_marks    = models.DecimalField(
                       max_digits=5, decimal_places=2,
                       default=100)
    exam_date      = models.DateField()
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'subject', 'exam_type')
        ordering = ['-exam_date']

    def __str__(self):
        return (f"{self.student.full_name()} — "
                f"{self.subject.name} — {self.exam_type}")

    def percentage(self):
        if self.total_marks > 0:
            return round(
                float(self.marks_obtained) /
                float(self.total_marks) * 100, 1)
        return 0

    def grade(self):
        pct = self.percentage()
        if pct >= 90: return 'A+'
        if pct >= 80: return 'A'
        if pct >= 70: return 'B+'
        if pct >= 60: return 'B'
        if pct >= 50: return 'C'
        if pct >= 40: return 'D'
        return 'F'


class FeeRecord(models.Model):
    STATUS_CHOICES = [
        ('paid',    'Paid'),
        ('pending', 'Pending'),
        ('overdue', 'Overdue'),
    ]

    student      = models.ForeignKey(
                     Student, on_delete=models.CASCADE,
                     related_name='fees')
    amount       = models.DecimalField(
                     max_digits=10, decimal_places=2)
    fee_type     = models.CharField(max_length=50)
    semester     = models.IntegerField()
    due_date     = models.DateField()
    paid_date    = models.DateField(null=True, blank=True)
    status       = models.CharField(
                     max_length=10,
                     choices=STATUS_CHOICES,
                     default='pending')
    remarks      = models.TextField(blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-due_date']

    def __str__(self):
        return (f"{self.student.full_name()} — "
                f"{self.fee_type} — {self.status}")


class Notice(models.Model):
    CATEGORY_CHOICES = [
        ('general',  'General'),
        ('exam',     'Exam'),
        ('holiday',  'Holiday'),
        ('event',    'Event'),
        ('urgent',   'Urgent'),
    ]

    title      = models.CharField(max_length=200)
    content    = models.TextField()
    category   = models.CharField(
                   max_length=20,
                   choices=CATEGORY_CHOICES,
                   default='general')
    department = models.ForeignKey(
                   Department, on_delete=models.SET_NULL,
                   null=True, blank=True,
                   related_name='notices')
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title