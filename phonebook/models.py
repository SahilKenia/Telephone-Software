from django.db import models


class Category(models.Model):
    type_number = models.PositiveIntegerField(primary_key=True)
    name = models.CharField(max_length=80, db_index=True)
    priority = models.PositiveIntegerField(default=0)
    sleep = models.BooleanField(default=False)

    class Meta:
        ordering = ["priority", "name"]

    def __str__(self) -> str:
        return self.name


class Contact(models.Model):
    code_number = models.PositiveIntegerField(db_index=True)
    name = models.CharField(max_length=120, db_index=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, to_field="type_number")

    class Meta:
        # FoxPro stores multiple rows with same codeno for different lines
        indexes = [
            models.Index(fields=["name", "code_number"]),
        ]
        ordering = ["name", "code_number", "id"]

    def __str__(self) -> str:
        return f"{self.name} ({self.code_number})"


class PhoneLine(models.Model):
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="lines")
    office = models.CharField(max_length=255, blank=True)
    residence = models.CharField(max_length=255, blank=True)
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = "Phone line"
        verbose_name_plural = "Phone lines"

    def __str__(self) -> str:
        parts = [p for p in [self.office, self.residence, self.note] if p]
        return " | ".join(parts) or "(empty)"
