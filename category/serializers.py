from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.Serializer):
    # print("hello")
    
    book_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = 
    
    