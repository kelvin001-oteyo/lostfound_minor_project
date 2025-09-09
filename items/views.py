

from django.views.generic import ListView, DetailView, CreateView
from .models import LostItem, FoundItem 
from .forms import LostItemForm, FoundItemForm
from django.urls import reverse_lazy
from django.shortcuts import render
from django.db.models import Q



class LostItemListView(ListView):
    model = LostItem
    template_name = "items/lostitem_list.html"
    context_object_name = "lost_items"
    paginate_by = 12


    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return LostItem.objects.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query) |
                Q(location__icontains=query) |
                Q(contact__icontains=query)
            ).distinct()
        return LostItem.objects.all()


class LostItemDetailView(DetailView):
    model = LostItem
    template_name = "items/lostitem_detail.html"
    context_object_name = "lost_item"


class LostItemCreateView(CreateView):
    model = LostItem
    form_class = LostItemForm
    template_name = "items/lost_form.html"
    success_url = reverse_lazy('items:lost_list')



class FoundItemListView(ListView):
    model = FoundItem
    template_name = "items/founditem_list.html"
    context_object_name = "found_items"
    paginate_by = 12

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return FoundItem.objects.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query) |
                Q(location__icontains=query) |
                Q(contact__icontains=query)
            ).distinct()
        return FoundItem.objects.all()
    

class FoundItemDetailView(DetailView):
    model = FoundItem
    template_name = "items/founditem_detail.html"
    context_object_name = "found_item"

class FoundItemCreateView(CreateView):
    model = FoundItem
    form_class = FoundItemForm
    template_name = "items/found_form.html"
    success_url = reverse_lazy('items:found_list')

