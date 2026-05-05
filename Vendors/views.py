from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Vendor
from .serializers import VendorSerializer
from .permissions import IsVendorUser, IsAdminRole


class VendorProfileCreateAPIView(APIView):
    permission_classes = [IsVendorUser]

    def post(self, request):
        if hasattr(request.user, 'vendor_profile'):
            return Response(
                {"error": "Vendor profile already exists"},
                status=400
            )

        serializer = VendorSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class VendorProfileAPIView(APIView):
    permission_classes = [IsVendorUser]

    def get(self, request):
        try:
            vendor = request.user.vendor_profile
        except:
            return Response({"error": "Vendor profile not found"}, status=404)

        serializer = VendorSerializer(vendor)
        return Response(serializer.data)

    def put(self, request):
        try:
            vendor = request.user.vendor_profile
        except:
            return Response({"error": "Vendor profile not found"}, status=404)

        serializer = VendorSerializer(vendor, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)


class VendorVerifyAPIView(APIView):
    permission_classes = [IsAdminRole]

    def patch(self, request, pk):
        try:
            vendor = Vendor.objects.get(pk=pk)
        except Vendor.DoesNotExist:
            return Response({"error": "Vendor not found"}, status=404)

        vendor.verified = True
        vendor.save()

        return Response({"message": "Vendor Verified Successfully"})