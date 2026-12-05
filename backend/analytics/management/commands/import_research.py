from pathlib import Path

from django.core.management.base import BaseCommand
from django.core.management.base import CommandError
from django.db import transaction

from analytics.models import ResearchRun
from analytics.services.notebook import execute_notebook
from analytics.services.research import build_research_payload


class Command(BaseCommand):
    help = "Import hasil penelitian Dynamic Markdown."

    def add_arguments(self, parser):
        parser.add_argument(
            "notebook",
            type=str
        )

    def handle(self, *args, **options):
        path = Path(
            options["notebook"]
        ).resolve()

        self.stdout.write(
            "Memulai pengolahan notebook penelitian..."
        )

        try:
            namespace = execute_notebook(
                path,
                logger=self.stdout.write
            )

            self.stdout.write(
                "Menjalankan optimasi diskon..."
            )

            payload = build_research_payload(
                namespace
            )

            with transaction.atomic():
                ResearchRun.objects.update_or_create(
                    pk=1,
                    defaults={
                        "source": path.name,
                        "payload": payload
                    }
                )

        except Exception as exc:
            raise CommandError(
                str(exc)
            ) from exc

        self.stdout.write(
            self.style.SUCCESS(
                "Data penelitian berhasil disimpan."
            )
        )

        self.stdout.write(
            f"Kandidat optimasi: {len(payload['products'])}"
        )