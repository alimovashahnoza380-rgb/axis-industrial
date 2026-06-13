from django.shortcuts import render

# Create your views here.

def home_page(requests):
    return render(requests, 'index.html')

def landing_page(requessts):
    return render(requessts, 'landing-page.html')

def the_observer(requests):
    return render(requests, 'the-observer.html')
