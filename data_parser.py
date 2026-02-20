import requester_program
import json

name_list = []
size_list = []
close_list = []
time_list = []
output_list = []
def Visualize_Data(time):
    with open('Asteroid_Visualizer_Data.json', 'r') as json_file:
        data = json.load(json_file)
        print(f"List of close Astroids for {time}:")
        today_data = data["near_earth_objects"][time]
        for element in today_data:
            name =  element["name"]
            size = element["estimated_diameter"]["miles"]["estimated_diameter_max"]
            hazard = element["is_potentially_hazardous_asteroid"]
            closest_distance = float(element["close_approach_data"][0]["miss_distance"]["miles"])
            time = element["close_approach_data"][0]["close_approach_date_full"]
            name_list.append(name)
            size_list.append(size)
            close_list.append(closest_distance)
            time_list.append(time)
            output_list.append(f"Name: {name}| Size (in Miles) {size:.02f}| Potentially Hazardous?: {hazard}| Closest Approach: {closest_distance:.02f}| Time: {time}")
            print(f"Name: {name}| Size (in Miles) {size:.02f}| Potentially Hazardous?: {hazard}| Closest Approach: {closest_distance:.02f}| Time: {time}")
    return 

