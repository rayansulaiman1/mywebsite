from django.shortcuts import render


def home(request):
    return render(request, 'palestine_site/home.html')