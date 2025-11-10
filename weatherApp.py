import requests
import json

#add saving forecast to file

while True:
    print("=== Forecast App ===")
    city = input("Enter city name (or 'exit' to quit): ").lower()
    if city.lower() == 'exit':
        break

    api = f"https://wttr.in/{city}?format=j1"
    try:
        response=requests.get(api)
        response.raise_for_status()
        data=response.json()
        print("What type of weather do you want to check?")
        print("1. Current")
        print("2. For 3 days")
        while True:
            try:
                answer=int(input())
                if answer == 1 or answer == 2 :
                    break
                else:
                    print("Provide a correct number!")
            except ValueError:
                print("Provide a correct number!")
        
        if answer==1:
            print(f"=== {city} ===")
            print(f"Temp {data['current_condition'][0]['temp_C']} C")
            print(f"Feels like {data['current_condition'][0]['FeelsLikeC']} C")
            print(f"Description {data['current_condition'][0]['weatherDesc'][0]['value']}")
            print(f"Wind {data['current_condition'][0]['windspeedKmph']} km/h")
            print(f"Pressure {data['current_condition'][0]['pressure']} hPa")
            print("======")
        elif answer==2:
            print(f"=== {city} ===")
            print("Forecast for 3 days")
            print("======")

            for dzien in data['weather'][:3]:
                data_str = dzien['date']
                temp_max = dzien['maxtempC']
                temp_min = dzien['mintempC']
                opis = dzien['hourly'][4]['weatherDesc'][0]['value']

                print(f"\n{data_str}")
                print(f"  Max: {temp_max}°C | Min: {temp_min}°C")
                print(f"  {opis}")

        

    except requests.exceptions.ConnectionError:
        print("Brak połączenia z internetem!")

    except requests.exceptions.Timeout:
        print("Przekroczono czas oczekiwania!")

    except requests.exceptions.RequestException as e:
        print(f"Błąd: {e}")
    except KeyError as e:
        print(f"Błąd parsowania danych: {e}")