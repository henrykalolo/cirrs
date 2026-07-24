from rest_framework import serializers
from .models import IngestionSource, IngestionJob, RawUsageFile, NormalizedPlay, DistributionBatch, DistributionLine


class IngestionSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = IngestionSource
        fields = '__all__'


class IngestionJobSerializer(serializers.ModelSerializer):
    class Meta:
        model = IngestionJob
        fields = '__all__'


class RawUsageFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = RawUsageFile
        fields = '__all__'


class NormalizedPlaySerializer(serializers.ModelSerializer):
    class Meta:
        model = NormalizedPlay
        fields = '__all__'


class DistributionBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = DistributionBatch
        fields = '__all__'


class DistributionLineSerializer(serializers.ModelSerializer):
    class Meta:
        model = DistributionLine
        fields = '__all__'


class CSVUploadSerializer(serializers.Serializer):
    ingestion_source = serializers.UUIDField()
    reporting_period = serializers.DateField(required=False)
    file = serializers.FileField()

    def validate_file(self, value):
        if not value.name.lower().endswith((".csv", ".txt")):
            raise serializers.ValidationError("Only CSV uploads are supported for this endpoint.")
        return value


class DistributionRequestSerializer(serializers.Serializer):
    reporting_period = serializers.DateField(required=False)


class SummaryRequestSerializer(serializers.Serializer):
    reporting_period = serializers.DateField(required=False)
