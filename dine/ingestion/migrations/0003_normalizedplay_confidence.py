import uuid
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('ingestion', '0002_distribution_models'),
    ]

    operations = [
        migrations.AddField(
            model_name='normalizedplay',
            name='confidence_score',
            field=models.IntegerField(blank=True, null=True),
        ),
    ]
