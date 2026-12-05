from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ResearchRun",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID"
                    )
                ),
                (
                    "source",
                    models.CharField(max_length=255)
                ),
                (
                    "payload",
                    models.JSONField(default=dict)
                ),
                (
                    "updated_at",
                    models.DateTimeField(auto_now=True)
                )
            ],
            options={
                "db_table": "research_runs"
            }
        )
    ]