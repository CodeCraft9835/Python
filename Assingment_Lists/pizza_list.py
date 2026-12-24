my_pizzas = ['Magerita' , 'Chesse Burst' , 'Panner ' , 'Corn Pizza' ]
print(my_pizzas)

friends_pizza = my_pizzas[:]
print(friends_pizza)

my_pizzas.append('Farmhouse')
print(my_pizzas)

friends_pizza.append('Red Chille & Capsicum')
print(friends_pizza)


print("My favourate pizza are :")
for my_pizza in my_pizzas :
    print(my_pizza)

print("My friends pizza are :")
for friend_pizza in friends_pizza :
     print(friend_pizza)