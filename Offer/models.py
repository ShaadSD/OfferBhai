from django.db import models
from django.utils.text import slugify

from Vendors.models import Vendor
from Category.models import Category


class Offer(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    vendor = models.ForeignKey(
        Vendor,
        on_delete=models.CASCADE,
        related_name='offers'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='offers'
    )

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    description = models.TextField()

    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = models.PositiveIntegerField(default=0)

    coupon_code = models.CharField(max_length=100, blank=True, null=True)

    expiry_date = models.DateField()

    featured = models.BooleanField(default=False)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    click_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.title)

        if self.original_price and self.discount_price:
            self.discount_percentage = int(
                ((self.original_price - self.discount_price)
                 / self.original_price) * 100
            )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title