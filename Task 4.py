from classes.class9 import Car
from tabulate import tabulate
import random

cars = []

for i in range(10):
    reg_num = "ABC-" + str(i+1)
    max_speed = random.randint(100, 200)
    car= Car(reg_num, max_speed)
    cars.append(car)

race = True
while race:
    for car in cars:
        car.accelerate(random.randint(-15,10))
        car.drive(1)
        if car.distance >= 10000:
            race = False

printable_cars = []
for car in cars:
    printable_cars.append(car.get_info())
table = tabulate(printable_cars, headers="keys", tablefmt="fancy_grid")
print(table)
