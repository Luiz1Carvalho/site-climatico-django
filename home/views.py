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
    return temperature, city_name

def get_ibge_code(city_name):
    url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"
    params = {
        "nome": city_name
    }

    response = requests.get(url, params=params)
    data = response.json()

    for city in data:
        if city["nome"].lower() == city_name.lower():
            return city["id"]

    if not data:
        print('cidade não encontrada')
        return None

def get_population(city_name):
    ibge_code = get_ibge_code(city_name)
    if not ibge_code:
        return None

    url = f"https://apisidra.ibge.gov.br/values/t/4714/n6/{ibge_code}/v/93/p/2022"
    response = requests.get(url)
    data = response.json()
    if not data or len(data) < 2:
        return None
    population = f"{int(data[1]['V']):,.0f}".replace(",", ".")
    return population

def search(request):
    query = request.GET.get('q')
    weather = get_weather(query)
    population = get_population(query)

    context = {
        'temperatura': weather[0],
        'cidade': weather[1],
        'text': f"Temperatura em {weather[1]}",
        'valor_pesquisa': query,
        'populacao': population
    }
    return render(request, 'home.html', context)
