# items/urls.py
from django.urls import path
from . import views

app_name = "items"

urlpatterns = [
    path("", views.LostItemListView.as_view(), name="home"),             # home -> lost list
    path("lost/", views.LostItemListView.as_view(), name="lost_list"),
    path("lost/new/", views.LostItemCreateView.as_view(), name="lost_create"),
    path("lost/<int:pk>/", views.LostItemDetailView.as_view(), name="lost_detail"),

    path("found/", views.FoundItemListView.as_view(), name="found_list"),
    path("found/new/", views.FoundItemCreateView.as_view(), name="found_create"),
    path("found/<int:pk>/", views.FoundItemDetailView.as_view(), name="found_detail"),
]
