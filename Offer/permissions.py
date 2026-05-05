from rest_framework.permissions import BasePermission
from Vendors.models import Vendor


class IsVerifiedVendor(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if request.user.role != 'vendor':
            return False

        try:
            vendor = request.user.vendor_profile
            return vendor.verified
        except Vendor.DoesNotExist:
            return False


class IsOfferOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.vendor.user == request.user