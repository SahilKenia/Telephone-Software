import csv
from pathlib import Path
from django.core.management.base import BaseCommand
from phonebook.models import Contact


class Command(BaseCommand):
    help = "Export all contacts to CSV (name, code_number, category, office, residence, note)"

    def add_arguments(self, parser):
        parser.add_argument("outfile", nargs="?", default="phonebook_export.csv")

    def handle(self, outfile: str, *args, **options):
        path = Path(outfile)
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "code_number", "category", "office", "residence", "note"])
            for c in Contact.objects.select_related("category").prefetch_related("lines"):
                for l in c.lines.all():
                    writer.writerow([
                        c.name,
                        c.code_number,
                        c.category.name,
                        l.office,
                        l.residence,
                        l.note,
                    ])
        self.stdout.write(self.style.SUCCESS(f"Exported to {path}"))
