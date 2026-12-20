bicycles = ['Honda' , 'Sizuki' , 'Hero honda' , 'Yamaha']
print(bicycles)
bicycles[2] = 'Hero'
print(bicycles)

# Appending the items in the bicycles list

bicycles.append('Royal Enflied' )
print(bicycles)
add_item = ['River' , 'Rajdut']
bicycles.append(add_item)
print(bicycles)

# Inserting a new element in the list at any specified index inside my original list

bicycles.insert(2,'TVS')
print(bicycles)

# Deleting items from the list

# 1) Using del 
del bicycles[6]
print(bicycles)

# 2) Using pop()

popped_motorcycle = bicycles.pop()
print(bicycles)
print(popped_motorcycle)

# Using remove()

bicycles.append('BMW')
print(bicycles)
bicycles.remove('BMW')
print(bicycles)
