from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Student, ContactMessage, NewsletterSubscriber, 
    FAQ, Feature, Project
)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'grade', 'study_type', 'status', 'created_at')
    list_filter = ('grade', 'study_type', 'status', 'created_at')
    search_fields = ('student_name', 'student_phone', 'parent_phone', 'governorate')
    readonly_fields = ('student_id', 'created_at', 'updated_at')
    fieldsets = (
        ('معلومات شخصية', {
            'fields': ('student_id', 'student_name', 'grade', 'governorate')
        }),
        ('معلومات التواصل', {
            'fields': ('student_phone', 'parent_phone')
        }),
        ('معلومات الدراسة', {
            'fields': ('study_type', 'status', 'notes')
        }),
        ('تواريخ', {
            'fields': ('created_at', 'updated_at', 'contacted_at', 'enrolled_at')
        }),
    )
    actions = ['mark_contacted', 'mark_enrolled']
    
    def mark_contacted(self, request, queryset):
        for student in queryset:
            student.mark_contacted()
        self.message_user(request, f'تم تحديث حالة {queryset.count()} طالب إلى "تم التواصل"')
    mark_contacted.short_description = 'تحديث الحالة إلى "تم التواصل"'
    
    def mark_enrolled(self, request, queryset):
        for student in queryset:
            student.mark_enrolled()
        self.message_user(request, f'تم تحديث حالة {queryset.count()} طالب إلى "مسجل"')
    mark_enrolled.short_description = 'تحديث الحالة إلى "مسجل"'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    actions = ['mark_read', 'mark_replied']
    
    def mark_read(self, request, queryset):
        queryset.update(status='read')
        self.message_user(request, f'تم تحديث حالة {queryset.count()} رسالة إلى "مقروء"')
    mark_read.short_description = 'تحديث الحالة إلى "مقروء"'
    
    def mark_replied(self, request, queryset):
        queryset.update(status='replied')
        self.message_user(request, f'تم تحديث حالة {queryset.count()} رسالة إلى "تم الرد"')
    mark_replied.short_description = 'تحديث الحالة إلى "تم الرد"'


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('email',)


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')
    ordering = ('order',)


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    ordering = ('order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'technologies', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description', 'technologies')
    ordering = ('order',)
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" />', obj.image.url)
        return 'لا توجد صورة'
    image_preview.short_description = 'معاينة الصورة'