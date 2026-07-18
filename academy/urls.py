from django.urls import path
from . import views

urlpatterns = [
    # HTML views
    path('', views.index, name='index'),
    path('success/', views.success_page, name='success'),
    
    # API endpoints
    path('api/register/', views.register_student, name='api_register'),
    path('api/contact/', views.contact_message, name='api_contact'),
    path('api/subscribe/', views.subscribe_newsletter, name='api_subscribe'),
    path('api/faqs/', views.get_faqs, name='api_faqs'),
    path('api/features/', views.get_features, name='api_features'),
    path('api/projects/', views.get_projects, name='api_projects'),
]