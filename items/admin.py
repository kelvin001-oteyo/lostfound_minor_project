from django.contrib import admin
from .models import LostItem, FoundItem

# Register your models here.
@admin.register(LostItem)
class LostItemAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "location", "date", "contact")
    search_fields = ("name", "location", "contact")
    list_filter = ("date", "location")


@admin.register(FoundItem)
class FoundItemAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "location", "date", "contact")
    search_fields = ("name", "location", "contact")
    list_filter = ("date", "location")
