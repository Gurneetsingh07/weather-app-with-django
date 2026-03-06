from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

# Dictionary mapping cities to background images
CITY_BACKGROUNDS = {
    'delhi': 'https://images.unsplash.com/photo-1587135941948-670b381f08ce?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'mumbai': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'bangalore': 'https://images.unsplash.com/photo-1596176530529-78163a4f7af2?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'chennai': 'https://images.unsplash.com/photo-1587135941948-670b381f08ce?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'kolkata': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'hyderabad': 'https://images.unsplash.com/photo-1596176530529-78163a4f7af2?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'pune': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'ahmedabad': 'https://images.unsplash.com/photo-1587135941948-670b381f08ce?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'jaipur': 'https://images.unsplash.com/photo-1596176530529-78163a4f7af2?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'lucknow': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'new york': 'https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'london': 'https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'paris': 'https://images.unsplash.com/photo-1502602898536-47ad22581b52?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'tokyo': 'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
    'sydney': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80',
}

def get_city_background(city):
    """Get background image for a city"""
    city_lower = city.lower()
    return CITY_BACKGROUNDS.get(city_lower, 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600')

def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Delhi'
    
    background_image = get_city_background(city)
    
    url= f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=0181d914ad5eb837017cf13141d23243"
    PARAMS = {'units': 'metric'}
    try:
        data= requests.get(url,PARAMS).json()
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()
        return render(request,'weatherapp/index.html', {
            'city': city, 
            'description': description, 
            'icon': icon, 
            'temp': temp, 
            'day': day, 
            'background_image': background_image,
            'exception_occurred': False
        })
    except:
        exception_occurred = True
        messages.error(request, 'entered data is not available to API')
        day = datetime.date.today()
        background_image = get_city_background('Delhi')
        return render(request,'weatherapp/index.html', {
            'city': 'delhi', 
            'description': 'clear sky', 
            'icon': '01d', 
            'temp': 25, 
            'day': day,
            'background_image': background_image,
            'exception_occurred': True
        })