import math

num_students = int(input('How many students are going? '))
num_teachers = int(input('How many teachers are going? '))
num_students_own_skates = int(input('How many students brought their own skates? '))

total_num_people = num_students + num_teachers   #gets the total number of people
num_bus = math.ceil(total_num_people / 50)

bus_cost = num_bus * 200
lunch_cost = (num_students * 5) + (num_teachers * 7)
rental_cost = (num_students - num_students_own_skates) * 4

print('Bus cost:', bus_cost)
print('Lunch cost:', lunch_cost)
print('Rental cost:', rental_cost)
print(f'Total cost: {lunch_cost + rental_cost + bus_cost}')