cars = ['bmw' , 'audi' , 'toyata' , 'subaru' ]
cars.sort()
print(cars)

cars.sort(reverse= True)
print(cars)

cars_add = ['bmw' , 'audi' , 'toyata' , 'subaru' , 'Nexa']
print(cars_add)

print(sorted(cars_add , reverse=False))
print(cars_add)
cars_add.reverse()
print(cars_add)
print(len(cars_add))