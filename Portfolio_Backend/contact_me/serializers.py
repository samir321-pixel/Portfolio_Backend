from rest_framework import serializers
from .models import *


class ViewerSerializer(serializers.ModelSerializer):
    class Meta:
        model = viewer
        fields = '__all__'
