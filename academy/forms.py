from django import forms
from .models import Student, ContactMessage

class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'student_name', 'grade', 'governorate',
            'student_phone', 'parent_phone', 'study_type', 'notes'
        ]
        widgets = {
            'student_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'اكتب الاسم بالكامل'}),
            'grade': forms.Select(attrs={'class': 'form-control'}),
            'governorate': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: القاهرة'}),
            'student_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '01xxxxxxxxx'}),
            'parent_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '01xxxxxxxxx'}),
            'study_type': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'أي ملاحظات إضافية...'}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'الاسم الكامل'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@email.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'رقم الهاتف'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'موضوع الرسالة'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'نص الرسالة...'}),
        }