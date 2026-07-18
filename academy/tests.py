from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse


class RegistrationViewTests(TestCase):
    def test_register_student_accepts_post_without_csrf_token(self):
        url = reverse('api_register')
        payload = {
            'student_name': 'أحمد',
            'grade': '10',
            'governorate': 'القاهرة',
            'student_phone': '01012345678',
            'parent_phone': '01012345679',
            'study_type': 'online',
            'notes': 'اختبار',
        }

        with patch('academy.views.send_registration_notification'):
            response = self.client.post(url, data=payload, content_type='application/json')

        self.assertEqual(response.status_code, 201)
        self.assertTrue(response.json()['success'])
