from django.db import models


class Report(models.Model):
    CATEGORY_CHOICES = [
        ("lights", "Broken Lights"),
        ("trash", "Trash"),
        ("water", "Missing Water"),
        ("roads", "Roads/Potholes"),
        ("other", "Other"),
    ]

    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=255)
    photo = models.ImageField(upload_to="reports/photos/", blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.get_category_display()} — {self.description[:30]}"
