from rest_framework import serializers
from .models import LoginLog

class LoginLogSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = LoginLog
        fields = ['id', 'user', 'username', 'timestamp', 'ip_address', 'user_agent']
