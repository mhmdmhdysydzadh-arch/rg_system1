from django.db import models
from django.conf import settings


# ---------- Model Project ----------
class Project(models.Model):
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# ---------- Model Contract ----------
class Contract(models.Model):
    project = models.ForeignKey(Project, on_delete=models.PROTECT)
    name = models.CharField(max_length=255)
    consultants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        limit_choices_to={'role': 'consultant'},
        blank=True
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# ---------- Model Asset ----------
class Asset(models.Model):
    ASSET_TYPES = (
        ('vm', 'Vm'),
        ('server', 'Server'),
        ('equipment', 'Equipment'),
    )

    contract = models.ForeignKey("Contract", on_delete=models.PROTECT)
    name = models.CharField(max_length=255)
    asset_type = models.CharField(max_length=50, choices=ASSET_TYPES)
    serial_number = models.CharField(max_length=255, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.asset_type}"