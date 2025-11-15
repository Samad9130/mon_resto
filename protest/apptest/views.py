from django.shortcuts import render
from django.http import HttpResponse
from .models import identite

# Create your views here.
def vue (request):
    affichage = identite.objects.all()


    return render (request , 'index.html',{"affhtml" : affichage})