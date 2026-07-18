from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db import transaction
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

import json
import logging
from .models import Student, ContactMessage, NewsletterSubscriber, FAQ, Feature, Project
from .serializers import (
    StudentRegistrationSerializer, ContactMessageSerializer,
    NewsletterSubscriberSerializer, FAQSerializer, FeatureSerializer, ProjectSerializer
)

logger = logging.getLogger(__name__)

# ============ HTML Views ============

def index(request):
    """Render the main page"""
    context = {
        'whatsapp_number': settings.WHATSAPP_NUMBER,
        'faqs': FAQ.objects.filter(is_active=True),
        'features': Feature.objects.filter(is_active=True),
        'projects': Project.objects.filter(is_active=True),
    }
    return render(request, 'academy/index.html', context)

def success_page(request):
    """Render success page after registration"""
    return render(request, 'academy/success.html')

# ============ API Views ============

@api_view(['POST'])
@permission_classes([AllowAny])
@csrf_exempt
def register_student(request):
    """Handle student registration"""
    serializer = StudentRegistrationSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response({
            'success': False,
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        with transaction.atomic():
            # Create student record
            student = Student.objects.create(
                student_name=serializer.validated_data['student_name'],
                grade=serializer.validated_data['grade'],
                governorate=serializer.validated_data['governorate'],
                student_phone=serializer.validated_data['student_phone'],
                parent_phone=serializer.validated_data['parent_phone'],
                study_type=serializer.validated_data['study_type'],
                notes=serializer.validated_data.get('notes', ''),
                status=Student.StatusChoices.PENDING
            )
            
            # Send notification email
            send_registration_notification(student)
            
            return Response({
                'success': True,
                'message': 'تم تسجيل الطالب بنجاح',
                'student_id': str(student.student_id)
            }, status=status.HTTP_201_CREATED)
            
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        return Response({
            'success': False,
            'message': 'حدث خطأ أثناء التسجيل، يرجى المحاولة مرة أخرى'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([AllowAny])
def contact_message(request):
    """Handle contact form submission"""
    serializer = ContactMessageSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response({
            'success': False,
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        message = serializer.save()
        send_contact_notification(message)
        
        return Response({
            'success': True,
            'message': 'تم إرسال رسالتك بنجاح'
        }, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        logger.error(f"Contact message error: {str(e)}")
        return Response({
            'success': False,
            'message': 'حدث خطأ، يرجى المحاولة مرة أخرى'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([AllowAny])
def subscribe_newsletter(request):
    """Handle newsletter subscription"""
    email = request.data.get('email')
    
    if not email:
        return Response({
            'success': False,
            'message': 'البريد الإلكتروني مطلوب'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        subscriber, created = NewsletterSubscriber.objects.get_or_create(
            email=email,
            defaults={'is_active': True}
        )
        
        if created:
            return Response({
                'success': True,
                'message': 'تم الاشتراك في النشرة البريدية بنجاح'
            })
        else:
            if not subscriber.is_active:
                subscriber.is_active = True
                subscriber.save()
                return Response({
                    'success': True,
                    'message': 'تم إعادة تفعيل اشتراكك'
                })
            return Response({
                'success': False,
                'message': 'هذا البريد الإلكتروني مشترك بالفعل'
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        logger.error(f"Newsletter subscription error: {str(e)}")
        return Response({
            'success': False,
            'message': 'حدث خطأ، يرجى المحاولة مرة أخرى'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_faqs(request):
    """Get all active FAQs"""
    faqs = FAQ.objects.filter(is_active=True)
    serializer = FAQSerializer(faqs, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_features(request):
    """Get all active features"""
    features = Feature.objects.filter(is_active=True)
    serializer = FeatureSerializer(features, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_projects(request):
    """Get all active projects"""
    projects = Project.objects.filter(is_active=True)
    serializer = ProjectSerializer(projects, many=True)
    return Response(serializer.data)

# ============ Helper Functions ============

def send_registration_notification(student):
    """Send email notification for new student registration"""
    subject = f'طلب تسجيل جديد - {student.student_name}'
    
    context = {
        'student': student,
        'whatsapp_number': settings.WHATSAPP_NUMBER,
    }
    
    # Admin email
    html_content = render_to_string('academy/emails/admin_registration.html', context)
    text_content = f"""
    طلب تسجيل جديد في Fadi Academy
    
    الاسم: {student.student_name}
    الصف: {student.get_grade_display()}
    المحافظة: {student.governorate}
    رقم الطالب: {student.student_phone}
    رقم ولي الأمر: {student.parent_phone}
    نوع الدراسة: {student.get_study_type_display()}
    
    تاريخ التسجيل: {student.created_at}
    """
    
    try:
        send_mail(
            subject=subject,
            message=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )
    except Exception as e:
        logger.error(f"Failed to send admin email: {str(e)}")

def send_contact_notification(message):
    """Send email notification for contact form"""
    subject = f'رسالة جديدة من {message.name}'
    
    context = {
        'message': message,
        'whatsapp_number': settings.WHATSAPP_NUMBER,
    }
    
    html_content = render_to_string('academy/emails/admin_contact.html', context)
    text_content = f"""
    رسالة جديدة من {message.name}
    
    البريد الإلكتروني: {message.email}
    الهاتف: {message.phone or 'غير متوفر'}
    
    الموضوع: {message.subject}
    
    الرسالة:
    {message.message}
    
    تاريخ الإرسال: {message.created_at}
    """
    
    try:
        send_mail(
            subject=subject,
            message=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )
    except Exception as e:
        logger.error(f"Failed to send contact email: {str(e)}")