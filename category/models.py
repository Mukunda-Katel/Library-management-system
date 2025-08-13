from django.db import models
from core.models import BaseModel
# Create your models here.


class Category(BaseModel):
    name = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "categories"
        ordering = ['name']
        
    def __str__(self):
        return self.name
    