from django.contrib import admin
from .models import Offer


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'vendor',
        'category',
        'original_price',
        'discount_price',
        'discount_percentage',
        'status',
        'featured',
        'click_count',
        'created_at'
    )

    list_filter = (
        'status',
        'featured',
        'category',
        'created_at'
    )

    search_fields = (
        'title',
        'description',
        'coupon_code'
    )

    prepopulated_fields = {'slug': ('title',)}

    readonly_fields = (
        'slug',
        'discount_percentage',
        'click_count',
        'created_at'
    )

    ordering = ('-created_at',)

    actions = ['approve_offers', 'reject_offers']

   
    def approve_offers(self, request, queryset):
        queryset.update(status='approved')
    approve_offers.short_description = "Approve selected offers"


    def reject_offers(self, request, queryset):
        queryset.update(status='rejected')
    reject_offers.short_description = "Reject selected offers"