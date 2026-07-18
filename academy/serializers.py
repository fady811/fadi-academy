from rest_framework import serializers
from .models import Student, ContactMessage, NewsletterSubscriber, FAQ, Feature, Project

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            'id', 'student_name', 'grade', 'governorate',
            'student_phone', 'parent_phone', 'study_type',
            'notes', 'status', 'created_at'
        ]
        read_only_fields = ['id', 'status', 'created_at']

class StudentRegistrationSerializer(serializers.Serializer):
    student_name = serializers.CharField(max_length=200)
    grade = serializers.ChoiceField(choices=Student.GradeChoices.choices)
    governorate = serializers.CharField(max_length=100)
    student_phone = serializers.CharField(max_length=11)
    parent_phone = serializers.CharField(max_length=11)
    study_type = serializers.ChoiceField(choices=Student.StudyTypeChoices.choices)
    notes = serializers.CharField(required=False, allow_blank=True)
    
    def validate_student_phone(self, value):
        import re
        if not re.match(r'^01[0125][0-9]{8}$', value):
            raise serializers.ValidationError('رقم الهاتف غير صحيح')
        return value
    
    def validate_parent_phone(self, value):
        import re
        if not re.match(r'^01[0125][0-9]{8}$', value):
            raise serializers.ValidationError('رقم الهاتف غير صحيح')
        return value

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'phone', 'subject', 'message', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']

class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = ['id', 'email', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']

class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['id', 'question', 'answer', 'order']

class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = ['id', 'title', 'description', 'icon', 'order']

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'technologies', 'image', 'demo_url', 'github_url', 'order']