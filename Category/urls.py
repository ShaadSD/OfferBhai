from django.urls import path
from .views import (
    CategoryListAPIView,
    CategoryCreateAPIView,
    CategoryDetailAPIView
)

urlpatterns = [
    path('', CategoryListAPIView.as_view()),
    path('create/', CategoryCreateAPIView.as_view()),
    path('<int:pk>/', CategoryDetailAPIView.as_view()),
]