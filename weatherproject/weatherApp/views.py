from django.shortcuts import render,HttpResponse
from django.contrib import messages
import requests
import datetime


def home(request):

    if 'city' in request.POST:
         city = request.POST['city']
    else:
         city = 'indore'
    city = request.GET.get('city', 'indore')  # FIXED

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=69f5c894a8b9226032d9af74ad9ea01b'
    PARAMS = {'units': 'metric'}
    
    

    try:
        data = requests.get(url, PARAMS).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

        day = datetime.date.today()

        return render(request, 'index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occured':False
        })
    except:
        exception_occured=True
        messages.error(request,'entered data is not available to API')
        day = datetime.date.today()
        return render(request, 'index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'indore',
            'exception_occured':exception_occured
        })