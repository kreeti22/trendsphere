import requests
import ephem
from datetime import datetime
from django.http import JsonResponse

def get_news(request):
    topic = request.GET.get('topic', 'space')
    response = requests.get(
        f'https://api.spaceflightnewsapi.net/v4/articles/?search={topic}&limit=10'
    )
    return JsonResponse(response.json())

def get_apod(request):
    response = requests.get(
        'https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY'
    )
    return JsonResponse(response.json())

def get_moon_phase(request):
    date_str = request.GET.get('date', datetime.today().strftime('%Y-%m-%d'))
    date = datetime.strptime(date_str, '%Y-%m-%d')
    moon = ephem.Moon(date)
    phase = moon.phase

    if phase < 10:
        name = "New Moon"
    elif phase < 40:
        name = "Crescent Moon"
    elif phase < 60:
        name = "Quarter Moon"
    elif phase < 90:
        name = "Gibbous Moon"
    else:
        name = "Full Moon"

    return JsonResponse({
        'date': date_str,
        'illumination': round(phase, 1),
        'phase_name': name,
        'next_full_moon': str(ephem.next_full_moon(date)),
        'next_new_moon': str(ephem.next_new_moon(date)),
    })
