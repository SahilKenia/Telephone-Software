from pathlib import Path
from typing import Dict, Tuple

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

try:
    from dbfread import DBF
except Exception as exc:  # pragma: no cover
    DBF = None  # type: ignore

from phonebook.models import Category, Contact, PhoneLine


class Command(BaseCommand):
    help = "Import FoxPro DBF files (TYPES.DBF, PHONE.DBF) into Django models"

    def add_arguments(self, parser):
        parser.add_argument("dbf_dir", nargs="?", default=".", help="Directory containing DBF files")
        parser.add_argument("--encoding", default="latin-1")

    def handle(self, dbf_dir: str, encoding: str, *args, **options):
        if DBF is None:
            raise CommandError("dbfread is not installed. pip install dbfread")

        base = Path(dbf_dir)
        types_path = base / "TYPES.DBF"
        phone_path = base / "PHONE.DBF"
        if not types_path.exists() or not phone_path.exists():
            raise CommandError("Missing TYPES.DBF or PHONE.DBF in %s" % base)

        self.stdout.write("Reading TYPES.DBF...")
        type_number_to_category: Dict[int, Category] = {}
        with transaction.atomic():
            for rec in DBF(str(types_path), encoding=encoding, ignore_missing_memofile=True):
                type_number = int(rec.get("TYPENO"))
                name = str(rec.get("TYPE") or "").strip()
                priority = int(rec.get("PRIORITY") or 0)
                sleep = bool(rec.get("SLEEP"))
                category, _ = Category.objects.update_or_create(
                    type_number=type_number,
                    defaults={"name": name, "priority": priority, "sleep": sleep},
                )
                type_number_to_category[type_number] = category

        self.stdout.write("Reading PHONE.DBF...")
        created_contacts = 0
        created_lines = 0
        with transaction.atomic():
            # We will group rows by (codeno, name, typeno)
            contact_cache: Dict[Tuple[int, str, int], Contact] = {}
            for rec in DBF(str(phone_path), encoding=encoding, ignore_missing_memofile=True):
                code_number = int(rec.get("CODENO") or 0)
                name = str(rec.get("NAME") or "").strip()
                type_number = int(rec.get("TYPENO") or 0)
                office = str(rec.get("OFF") or "").strip()
                residence = str(rec.get("RES") or "").strip()
                note = str(rec.get("NOTE") or "").strip()

                if not name:
                    # Skip malformed rows
                    continue

                key = (code_number, name, type_number)
                contact = contact_cache.get(key)
                if contact is None:
                    category = type_number_to_category.get(type_number)
                    if category is None:
                        category = Category.objects.create(
                            type_number=type_number, name=f"Type {type_number}")
                        type_number_to_category[type_number] = category
                    contact = Contact.objects.create(
                        code_number=code_number, name=name, category=category
                    )
                    contact_cache[key] = contact
                    created_contacts += 1

                PhoneLine.objects.create(
                    contact=contact, office=office, residence=residence, note=note
                )
                created_lines += 1

        self.stdout.write(self.style.SUCCESS(
            f"Imported {created_contacts} contacts and {created_lines} lines."
        ))
