from django.urls import path

from .views import HealthView, BtsHeadLineView, BtsPostView

app_name = "bts"

urlpatterns = [
    path("health/", HealthView.as_view(), name="health"),
    path("headline/", BtsHeadLineView.as_view(), name="headline"),
    path("posts/", BtsPostView.as_view(), name="posts"),
]
