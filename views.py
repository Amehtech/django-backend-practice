from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from . models import destination as Destination

def index(request):
    Dests = Destination.objects.all()

    return render(request, "index.html",{'Dests': Dests} )
def register(request):
    return render(request, 'register.html')
