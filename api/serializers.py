from rest_framework import serializers


class UserStatisticsSerializer(serializers.Serializer):
    username = serializers.CharField(
        max_length=20,
    )
