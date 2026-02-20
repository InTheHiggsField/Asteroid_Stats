import data_parser
from data_parser import *
import matplotlib.pyplot as plt
import numpy as np
import requester_program

start_time = input("Start Time: ")
end_time = input("End Time: ")
time = input("Query Time: ")
requester_program.request_func(start_time, end_time)
data_parser.Visualize_Data(time)

fig, ax = plt.subplots()
ax.set_title("Asteroid Scatter Plot")
for close_item, size_item, name_item in zip(close_list, size_list, name_list):
    ax.scatter([close_item], [size_item], label=name_item)
plt.legend()
ax.set_xlabel("Closest Proximity (x 10million miles)")
ax.set_ylabel("Size (in Miles)")
plt.show()

