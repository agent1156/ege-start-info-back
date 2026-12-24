from django.views.decorators.csrf import csrf_exempt
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import ContactRequest
from .serializers import ContactRequestSerializer

@csrf_exempt
class ContactRequestCreateView(generics.CreateAPIView):
    """
    API для приема заявок с формы обратной связи.
    Разрешает доступ без авторизации (AllowAny).
    """
    queryset = ContactRequest.objects.all()
    serializer_class = ContactRequestSerializer
    permission_classes = [AllowAny]