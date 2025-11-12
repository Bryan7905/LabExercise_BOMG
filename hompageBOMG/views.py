from django.shortcuts import render

def homepage_views(request):
    return render(request, 'homepage.html')

def login_view(request):
    return render(request, 'login.html')


def about_us_view(request):
    return render(request, 'aboutus.html')

def contact_us_view(request):
    return render(request, 'contactus.html')