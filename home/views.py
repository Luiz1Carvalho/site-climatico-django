from django.shortcuts import render
import requests

def home(request):
    return render(request, 'home.html')

def get_weather(city_name):
    api_key = "bc21f12bb01ea1262a4185e1cedb7766"

    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "appid": api_key,
        "q": city_name
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data.get("cod") != 200:
        print(f"Erro: {data.get('message', 'Erro desconhecido')}")
        return None, None

    temperature = round(data["main"]["temp"] - 273.15, 2)
    print('Cidade encontrada')
    return temperature, city_name

def search(request):
    query = request.GET.get('q')
    weather = get_weather(query)
    context = {
        'temperatura': weather[0],
        'cidade': weather[1],
        'text': f"Temperatura em {weather[1]}",
        'valor_pesquisa': query
    }
    return render(request, 'home.html', context)
