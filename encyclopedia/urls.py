from django.urls import path

from . import views

urlpatterns = [
    path("wiki/", views.index, name="index"),
    path("wiki/<str:title>", views.entry, name="entry"),
    path("wiki/search/", views.search, name="search"),
    path("wiki/newpage/", views.newpage, name="newpage"),
    path("wiki/<str:title>/edit", views.edit_page, name="edit_page"),
    path("wiki/random/", views.random_page, name="random_page")
]