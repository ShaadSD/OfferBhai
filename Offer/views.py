from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from .models import Offer
from .serializers import OfferSerializer
from .permissions import IsVerifiedVendor, IsOfferOwner


class OfferCreateAPIView(APIView):
    permission_classes = [IsVerifiedVendor]

    def post(self, request):
        serializer = OfferSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(vendor=request.user.vendor_profile)
            print(request.user)
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class OfferListAPIView(APIView):
    def get(self, request):
        offers = Offer.objects.filter(status='approved')

        search = request.GET.get('search')
        category = request.GET.get('category')
        min_discount = request.GET.get('min_discount')
        max_discount = request.GET.get('max_discount')
        sort_by = request.GET.get('sort_by')

        # Search
        if search:
            offers = offers.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(coupon_code__icontains=search)
            )

        # Filter by Category
        if category:
            offers = offers.filter(category__id=category)

        # Discount Range
        if min_discount:
            offers = offers.filter(discount_percentage__gte=min_discount)

        if max_discount:
            offers = offers.filter(discount_percentage__lte=max_discount)

        # Sorting
        if sort_by == 'latest':
            offers = offers.order_by('-created_at')

        elif sort_by == 'highest_discount':
            offers = offers.order_by('-discount_percentage')

        elif sort_by == 'popular':
            offers = offers.order_by('-click_count')

        serializer = OfferSerializer(offers, many=True)
        return Response(serializer.data)


class OfferDetailAPIView(APIView):
    def get(self, request, slug):
        try:
            offer = Offer.objects.get(slug=slug, status='approved')
        except Offer.DoesNotExist:
            return Response({"error": "Offer not found"}, status=404)

        offer.click_count += 1
        offer.save()

        serializer = OfferSerializer(offer)
        return Response(serializer.data)


class OfferUpdateDeleteAPIView(APIView):
    permission_classes = [IsVerifiedVendor, IsOfferOwner]

    def put(self, request, pk):
        try:
            offer = Offer.objects.get(pk=pk)
        except Offer.DoesNotExist:
            return Response({"error": "Offer not found"}, status=404)

        self.check_object_permissions(request, offer)

        serializer = OfferSerializer(offer, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            offer = Offer.objects.get(pk=pk)
        except Offer.DoesNotExist:
            return Response({"error": "Offer not found"}, status=404)

        self.check_object_permissions(request, offer)

        offer.delete()

        return Response({"message": "Offer deleted"})
    

class FeaturedOfferAPIView(APIView):
    def get(self, request):
        offers = Offer.objects.filter(
            status='approved',
            featured=True
        ).order_by('-created_at')

        serializer = OfferSerializer(offers, many=True)
        return Response(serializer.data)