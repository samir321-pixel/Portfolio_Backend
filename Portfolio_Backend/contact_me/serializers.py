from rest_framework import serializers
from .models import *


class ViewerSerializer(serializers.ModelSerializer):
    class Meta:
        model = viewer
        fields = '__all__'


class ViewerCountSerializer(serializers.ModelSerializer):
    class Meta:
        model = ViewerCounter
        fields = '__all__'
