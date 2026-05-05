from django.urls import path
from .views import (
    VendorProfileCreateAPIView,
    VendorProfileAPIView,
    VendorVerifyAPIView
)

urlpatterns = [
    path('create/', VendorProfileCreateAPIView.as_view()),
    path('me/', VendorProfileAPIView.as_view()),
    path('verify/<int:pk>/', VendorVerifyAPIView.as_view()),
]