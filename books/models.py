from django.db import models
from core.models import BaseModel

# Create your models here.

class Book(BaseModel):
    title = models.CharField(max_length=200)
    # author = models.
    # category= models.
    published_date = models.DateField()
    description = models.TextField()
    
    
    class Meta:
        models.Index(fields=['title'])
        models.Index(fields=['author'])
        models.Index(fields=['category'])
        
        
    def __str__(self):
        return self.name
        
