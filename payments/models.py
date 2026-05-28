from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Purchase(models.Model):

    MATERIAL_TYPES = (
        ("study_material", "Study Material"),
        ("mock_test", "Mock Test"),
        ("test_series", "Test Series"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    material_id = models.IntegerField()

    material_type = models.CharField(max_length=50, choices=MATERIAL_TYPES)

    amount = models.IntegerField()

    payment_id = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user} - {self.material_type}"