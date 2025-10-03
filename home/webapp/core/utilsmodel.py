from django.db import models
from django.utils import timezone
import uuid
class BaseModel(models.Model):
     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
     create_date=models.DateField(default=timezone.now().date())
     updated_date=models.DateField(default=timezone.now().date())