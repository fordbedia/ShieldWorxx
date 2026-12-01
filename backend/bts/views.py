from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import BtsHeadline, BtsPost
from .serializers import BtsPostSerializer, BtsHeadlineSerializer


class HealthView(APIView):
    """Liveness check for the beneaththesyntax.com API."""

    def get(self, request):
        return Response({"status": "ok", "app": "bts"})

class BtsHeadLineView(APIView):
    def get(self, request):
        headline = get_object_or_404(BtsHeadline, pk=1)
        serializer = BtsHeadlineSerializer(headline).data
        return Response(serializer)

class BtsPostView(APIView):
    def get(self, request):
        post = BtsPost.objects.order_by('-created_at').all()
        return Response(BtsPostSerializer(post, many=True).data)