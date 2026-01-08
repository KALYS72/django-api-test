from rest_framework import serializers
from API.models import APIRequest

class APIRequestSerializer(serializers.ModelSerializer):
    question = serializers.CharField(
        required=True,        
        allow_blank=False,        
    )
    
    class Meta:
        model = APIRequest
        fields = "__all__"