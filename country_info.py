import requests

def get_country_info(country_name):
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    response = requests.get(url)
    
    if response.status_code != 200:
        print("Помилка: не вдалося отримати дані про країну")
        return

    data = response.json()[0]
    official_name = data['name']['official']
    capital = data['capital'][0] if 'capital' in data else "Немає даних"
    flag = data['flag']
    population = "{:,}".format(data['population']).replace(",", " ")
    latlng = data['latlng'] if 'latlng' in data else ["Н/Д", "Н/Д"]

    print("\n*** ІНФОРМАЦІЯ ПРО КРАЇНУ ***")
    print(f"Офіційна назва: {official_name}")
    print(f"Столиця: {capital}")
    print(f"Прапор: {flag}")
    print(f"Населення: {population} осіб")
    print(f"\nГеографічне положення: {official_name} розташована приблизно на широті {latlng[0]} та довготі {latlng[1]}.")

country_name = input("Введіть назву країни: ").strip()
get_country_info(country_name)
