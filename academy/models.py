from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone
import uuid

class Student(models.Model):
    class GradeChoices(models.TextChoices):
        GRADE_10 = '10', 'الصف العاشر'
        GRADE_11 = '11', 'الصف الحادي عشر'
        GRADE_12 = '12', 'الصف الثاني عشر'
    
    class StudyTypeChoices(models.TextChoices):
        ONLINE = 'online', 'Online'
        OFFLINE = 'offline', 'Offline'
    
    class StatusChoices(models.TextChoices):
        PENDING = 'pending', 'قيد الانتظار'
        CONTACTED = 'contacted', 'تم التواصل'
        ENROLLED = 'enrolled', 'مسجل'
        REJECTED = 'rejected', 'مرفوض'
    
    # Personal Information
    student_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student_name = models.CharField(max_length=200, verbose_name="اسم الطالب")
    grade = models.CharField(max_length=2, choices=GradeChoices.choices, verbose_name="الصف الدراسي")
    governorate = models.CharField(max_length=100, verbose_name="المحافظة")
    student_phone = models.CharField(
        max_length=11,
        validators=[RegexValidator(r'^01[0125][0-9]{8}$')],
        verbose_name="رقم الطالب"
    )
    parent_phone = models.CharField(
        max_length=11,
        validators=[RegexValidator(r'^01[0125][0-9]{8}$')],
        verbose_name="رقم ولي الأمر"
    )
    study_type = models.CharField(max_length=10, choices=StudyTypeChoices.choices, verbose_name="نوع الدراسة")
    
    # Additional Information
    notes = models.TextField(blank=True, verbose_name="ملاحظات")
    status = models.CharField(max_length=10, choices=StatusChoices.choices, default=StatusChoices.PENDING, verbose_name="الحالة")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ التسجيل")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخر تحديث")
    contacted_at = models.DateTimeField(null=True, blank=True, verbose_name="تاريخ التواصل")
    enrolled_at = models.DateTimeField(null=True, blank=True, verbose_name="تاريخ التسجيل النهائي")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "طالب"
        verbose_name_plural = "الطلاب"
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['grade']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.student_name} - {self.get_grade_display()}"
    
    def mark_contacted(self):
        self.status = self.StatusChoices.CONTACTED
        self.contacted_at = timezone.now()
        self.save()
    
    def mark_enrolled(self):
        self.status = self.StatusChoices.ENROLLED
        self.enrolled_at = timezone.now()
        self.save()


class ContactMessage(models.Model):
    class StatusChoices(models.TextChoices):
        NEW = 'new', 'جديد'
        READ = 'read', 'مقروء'
        REPLIED = 'replied', 'تم الرد'
    
    name = models.CharField(max_length=200, verbose_name="الاسم")
    email = models.EmailField(verbose_name="البريد الإلكتروني")
    phone = models.CharField(max_length=20, blank=True, verbose_name="رقم الهاتف")
    subject = models.CharField(max_length=200, verbose_name="الموضوع")
    message = models.TextField(verbose_name="الرسالة")
    status = models.CharField(max_length=10, choices=StatusChoices.choices, default=StatusChoices.NEW, verbose_name="الحالة")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإرسال")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "رسالة تواصل"
        verbose_name_plural = "رسائل التواصل"
    
    def __str__(self):
        return f"{self.name} - {self.subject}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="البريد الإلكتروني")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الاشتراك")
    
    class Meta:
        verbose_name = "مشترك في النشرة"
        verbose_name_plural = "المشتركين في النشرة"
    
    def __str__(self):
        return self.email


class FAQ(models.Model):
    question = models.TextField(verbose_name="السؤال")
    answer = models.TextField(verbose_name="الإجابة")
    order = models.PositiveIntegerField(default=0, verbose_name="الترتيب")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "سؤال شائع"
        verbose_name_plural = "الأسئلة الشائعة"
    
    def __str__(self):
        return self.question[:50]


class Feature(models.Model):
    class IconChoices(models.TextChoices):
        BRIEFCASE = 'briefcase', 'حقيبة'
        LAPTOP_CODE = 'laptop-code', 'برمجة'
        DIAGRAM_PROJECT = 'diagram-project', 'مشاريع'
        PEOPLE_ROOF = 'people-roof', 'متابعة'
        CLIPBOARD_CHECK = 'clipboard-check', 'واجبات'
        DISPLAY = 'display', 'شاشة'
        CHALKBOARD = 'chalkboard', 'سبورة'
        PEN = 'pen', 'قلم'
        FILE_CIRCLE_CHECK = 'file-circle-check', 'اختبارات'
        CHART_LINE = 'chart-line', 'تقدم'
        GRADUATION_CAP = 'graduation-cap', 'شهادة'
        USER_GROUP = 'user-group', 'مجموعة'
        HEADSET = 'headset', 'دعم'
        HAMMER = 'hammer', 'تطبيق'
    
    title = models.CharField(max_length=100, verbose_name="العنوان")
    description = models.TextField(verbose_name="الوصف")
    icon = models.CharField(max_length=30, choices=IconChoices.choices, verbose_name="الأيقونة")
    order = models.PositiveIntegerField(default=0, verbose_name="الترتيب")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "ميزة"
        verbose_name_plural = "الميزات"
    
    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان المشروع")
    description = models.TextField(verbose_name="وصف المشروع")
    technologies = models.CharField(max_length=200, verbose_name="التقنيات المستخدمة")
    image = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name="صورة المشروع")
    demo_url = models.URLField(blank=True, verbose_name="رابط العرض")
    github_url = models.URLField(blank=True, verbose_name="رابط GitHub")
    order = models.PositiveIntegerField(default=0, verbose_name="الترتيب")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "مشروع"
        verbose_name_plural = "المشاريع"
    
    def __str__(self):
        return self.title