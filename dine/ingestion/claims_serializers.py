from rest_framework import serializers
from .models import UnmatchedClaim


class UnmatchedClaimSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnmatchedClaim
        fields = '__all__'
