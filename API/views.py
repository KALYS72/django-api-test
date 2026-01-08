from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from .serializers import APIRequestSerializer
from .models import APIRequest
from google import genai
import requests

client = genai.Client(api_key=settings.API_KEY)

@api_view(['GET'])
def get_all_requests(request):
    api_requests = APIRequest.objects.all().order_by('-timestamp')
    serializer = APIRequestSerializer(api_requests, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def ask_question(request):
    serializer = APIRequestSerializer(data=request.data)
    if serializer.is_valid():
        question = serializer.validated_data['question']
        try:
            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=question
            )
            answer = response.text
            api_request = APIRequest.objects.create(
                question=question,
                answer=answer
            )
            return Response({
                "id": api_request.id,
                "question": api_request.question,
                "answer": api_request.answer,
                "timestamp": api_request.timestamp
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({
                "error": {
                    "code": "API_ERROR",
                    "message": str(e)
                }
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    error_message = serializer.errors.get('question', ['Invalid data'])[0]
    return Response(
        { 
            "error": {
                "code": "VALIDATION_ERROR", 
                "message": error_message
            }
        }, 
    status=status.HTTP_400_BAD_REQUEST)

