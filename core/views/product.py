from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render
from ..models import Product



def product(request, name):
    try:
        product = Product.objects.get(title=name)
    except Product.DoesNotExist:
        return HttpResponseNotFound("Proizvod koji trazite nije pronadjen!")

    return render(request, 'product.html', {"product": product})