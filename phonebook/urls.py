from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("series/", views.series, name="series"),
    path("category/", views.category_report, name="category"),
    path("whoisit/", views.who_is_it, name="whoisit"),
    path("directory/", views.directory, name="directory"),
    path("categories/", views.categories, name="categories"),
    path("categories/<int:pk>/delete/", views.category_delete, name="category_delete"),
    path("contacts/", views.contacts_view, name="contacts"),
    path("contacts/<int:pk>/delete/", views.contact_delete, name="contact_delete"),
]
