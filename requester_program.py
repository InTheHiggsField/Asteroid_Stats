import requests
import json

def request_func(start, end):
    try:
        #the file api_key.txt in this case will be any file where you store your respective api key.
        with open("api_key.txt", "r") as f:
            api_key = f.read()
    except Exception as e:
        print(e)
    url = f"https://api.nasa.gov/neo/rest/v1/feed?start_date={start}&end_date={end}&api_key=" + api_key
    print("Requesting data...")
    response = requests.get(url)
    try:
        
        with open("Asteroid_Visualizer_Data.json", "w") as f:
            json.dump(response.json(), f, indent=4)
            print("data saved")
    except Exception as e:
        print(e)
    return

    

