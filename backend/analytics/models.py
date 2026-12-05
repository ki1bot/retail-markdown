from django.db import models


class ResearchRun(models.Model):
    source = models.CharField(max_length=255)

    payload = models.JSONField(default=dict)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "research_runs"

    def __str__(self):
        return self.source