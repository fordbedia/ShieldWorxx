from rest_framework.response import Response
from rest_framework.views import APIView


class HealthView(APIView):
    """Liveness check for the beneaththesyntax.com API."""

    def get(self, request):
        return Response({"status": "ok", "app": "bts"})
