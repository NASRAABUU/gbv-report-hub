# reports/urls.py

from django.urls import path
from django.contrib.auth import views as auth_views  # <-- This line was missing or incomplete

from .views import HomePageView, ReportCreateView, ThankYouView, admin_dashboard, ContactView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('report/', ReportCreateView.as_view(), name='report'),
    path('thank-you/', ThankYouView.as_view(), name='thank_you'),
    path('dashboard/', admin_dashboard, name='dashboard'),
      path('contact/', ContactView.as_view(), name='contact'),

    # Auth URLs
    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]