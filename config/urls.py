from django.http import HttpResponse
from django.urls import path
import os

print("🔥 DJANGO ESTÁ LEYENDO ESTE urls.py 🔥")
print("RUTA:", os.path.abspath(__file__))

def test(request):
    return HttpResponse("🔥 MAKERLAB 4 FUNCIONANDO 🔥")

urlpatterns = [
    path('', test),
]