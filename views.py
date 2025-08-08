from django.db.models.manager import BaseManager
from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Book, Order
from django.urls import reverse_lazy
from django.db.models import Q
from django.http import JsonResponse
import json

class BookListView(ListView):
    model = Book
    template_name = 'list.html'

class BookDetailsView(DetailView):
    model = Book
    template_name = 'detail.html'
class SearchResultsListView(ListView):
    model = Book
    template_view='search_results.html'

    def get_queryset(self) -> BaseManager[Book]:
        query = self.request.GET.get('q')
        return Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query)
        )
class BookCheckoutView(LoginRequiredMixin, DetailView):
    model = Book
    template_name = 'checkout.html'
    login_url = 'login'

def paymentComplete(request):
    body = json.loads(request.body)
    print('BODY:', body)
    product = Book.objects.get(id=body['productId'])
    Order.objects.create(
        product=product
    )
    return JsonResponse('Payment completed!', safe=False)