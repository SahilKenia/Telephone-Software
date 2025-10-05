from django.contrib import admin
from .models import Category, Contact, PhoneLine


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("type_number", "name", "priority", "sleep")
    list_filter = ("sleep",)
    search_fields = ("name",)


class PhoneLineInline(admin.TabularInline):
    model = PhoneLine
    extra = 0


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "code_number", "category")
    list_filter = ("category",)
    search_fields = ("name", "code_number")
    inlines = [PhoneLineInline]
