from django.urls import path
from .views import (
    OfferCreateAPIView,
    OfferListAPIView,
    OfferDetailAPIView,
    OfferUpdateDeleteAPIView,
    FeaturedOfferAPIView
)

urlpatterns = [
    path('', OfferListAPIView.as_view()),
    path('create/', OfferCreateAPIView.as_view()),
    path('<slug:slug>/', OfferDetailAPIView.as_view()),
    path('<int:pk>/manage/', OfferUpdateDeleteAPIView.as_view()),
    path('featured/', FeaturedOfferAPIView.as_view()),
]