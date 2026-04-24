from django.urls import path
from .views import *

urlpatterns = [
    path('shorten/', create_short_url),
    path('<str:short_code>', redirect_url),
]