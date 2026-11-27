from rest_framework import serializers
from .models import BtsPost, BtsHeadline


class BtsPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BtsPost
        fields = '__all__'

class BtsHeadlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = BtsHeadline
        fields = '__all__'