from django.http import HttpResponse
from django.shortcuts import render
from rest_framework import generics
from .models import Leitura
from .serializers import LeituraCreateSerializer

class LeituraCreateAPIView(generics.CreateAPIView):
    queryset = Leitura.objects.all()
    serializer_class = LeituraCreateSerializer

def index(request):
    return render(request, 'front/index.html')

    
