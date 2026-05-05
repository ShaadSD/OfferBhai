from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class Vendor(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="vendor_profile"
    )

    business_name = models.CharField(max_length=255)
    business_logo = models.ImageField(upload_to='vendors/', blank=True, null=True)
    website = models.URLField(blank=True, null=True)

    verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.business_name