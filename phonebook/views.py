from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Contact, Category
from django import forms


def home(request: HttpRequest) -> HttpResponse:
    query = request.GET.get("q", "").strip()
    contacts = []
    if query:
        contacts = (
            Contact.objects.filter(
                Q(name__icontains=query) | Q(lines__office__icontains=query) | Q(lines__residence__icontains=query)
            )
            .select_related("category")
            .prefetch_related("lines")
            .distinct()
        )
    context = {"query": query, "contacts": contacts}
    return render(request, "phonebook/home.html", context)


def series(request: HttpRequest) -> HttpResponse:
    letter = request.GET.get("letter", "").strip().upper()[:1]
    contacts = []
    if letter:
        contacts = (
            Contact.objects.filter(name__istartswith=letter)
            .select_related("category")
            .prefetch_related("lines")
        )
    return render(request, "phonebook/series.html", {"letter": letter, "contacts": contacts})


def category_report(request: HttpRequest) -> HttpResponse:
    categories = Category.objects.all()
    selected = request.GET.get("category")
    contacts = []
    if selected:
        contacts = (
            Contact.objects.filter(category__type_number=selected)
            .select_related("category")
            .prefetch_related("lines")
        )
    return render(request, "phonebook/category.html", {"categories": categories, "selected": selected, "contacts": contacts})


def who_is_it(request: HttpRequest) -> HttpResponse:
    number = (request.GET.get("num") or "").strip()
    contacts = []
    if number:
        contacts = (
            Contact.objects.filter(Q(lines__office__icontains=number) | Q(lines__residence__icontains=number))
            .select_related("category")
            .prefetch_related("lines")
            .distinct()
        )
    return render(request, "phonebook/whoisit.html", {"number": number, "contacts": contacts})


def directory(request: HttpRequest) -> HttpResponse:
    contacts = (
        Contact.objects.all().select_related("category").prefetch_related("lines")
    )
    return render(request, "phonebook/directory.html", {"contacts": contacts})


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["type_number", "name", "priority", "sleep"]


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["code_number", "name", "category"]


def categories(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("categories")
    else:
        form = CategoryForm()
    return render(request, "phonebook/categories.html", {"form": form, "items": Category.objects.all()})


def category_delete(request: HttpRequest, pk: int) -> HttpResponse:
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect("categories")
    return render(request, "phonebook/confirm_delete.html", {"obj": category})


def contacts_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contacts")
    else:
        form = ContactForm()
    return render(request, "phonebook/contacts.html", {"form": form, "items": Contact.objects.select_related("category")})


def contact_delete(request: HttpRequest, pk: int) -> HttpResponse:
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == "POST":
        contact.delete()
        return redirect("contacts")
    return render(request, "phonebook/confirm_delete.html", {"obj": contact})
