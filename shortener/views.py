import string
import random
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import URL
from django.shortcuts import redirect, get_object_or_404
from django.core.cache import cache
from django.core.cache import cache
from django.shortcuts import redirect, get_object_or_404

from .serializers import URLSerializer

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


@api_view(['POST'])
def create_short_url(request):
    serializer = URLSerializer(data=request.data)

    if serializer.is_valid():
        short_code = generate_short_code()

        # ensure uniqueness
        while URL.objects.filter(short_code=short_code).exists():
            short_code = generate_short_code()

        serializer.save(short_code=short_code)

        return Response({
            "original_url": serializer.data['original_url'],
            "short_url": f"http://127.0.0.1:8000/{short_code}"
        })

    return Response(serializer.errors, status=400)


from django.core.cache import cache

def redirect_url(request, short_code):
    original_url = cache.get(short_code)

    if not original_url:
        print("❌ Cache MISS")
        url = get_object_or_404(URL, short_code=short_code)
        original_url = url.original_url

        cache.set(short_code, original_url, timeout=3600)
    else:
        print("✅ Cache HIT")

    return redirect(original_url)
