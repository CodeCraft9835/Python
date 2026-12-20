guest_list = ['Shree' , 'Krishna' , 'Rajeev' , 'Sourav' ]
print(f'Hey {guest_list[0]}, I am inviting you for dinner at my home tonight.')
print(f'Hey {guest_list[1]}, I am inviting you for dinner at my home tonight.')
print(f'Hey {guest_list[2]}, I am inviting you for dinner at my home tonight.')
print(f'Hey {guest_list[3]}, I am inviting you for dinner at my home tonight.')

print(f"Sorry guys our friend {guest_list[1]} , will not join us tonight. \n Instead of him a new member is going to join us tonight and she is Ridhi Sinha .")
guest_list.pop(1)
guest_list.insert(1,'Ridhi Sinha')
print(guest_list)
print(f'Hey {guest_list[0]}, I am inviting you for dinner at my home tonight.')
print(f'Hey {guest_list[1]}, I am inviting you for dinner at my home tonight.')
print(f'Hey {guest_list[2]}, I am inviting you for dinner at my home tonight.')
print(f'Hey {guest_list[3]}, I am inviting you for dinner at my home tonight.')

print('Gyus , I got a bigger dinner table so we will add more new invites tonight.')
guest_list.insert(0,'Anurag')
guest_list.insert(3,'Sadhna')
guest_list.append('Riya')
print(guest_list)

print('Sorry guys , My dinner table was not deliverd today so i have a space for only 2 people so i invite my best friends so , next time we  will sure  meet at dinner .')
print(f'Soory we will invite you next time , {guest_list.pop()}')
print(f'Soory we will invite you next time , {guest_list.pop()}')
print(f'Soory we will invite you next time , {guest_list.pop()}')
print(f'Soory we will invite you next time , {guest_list.pop()}')
print(f'Soory we will invite you next time , {guest_list.pop()}')

print(f'You are still invited today at dinner ,{guest_list[0]}')
print(f'You are still invited today at dinner ,{guest_list[1]}')
del guest_list[0]
del guest_list[0]
print(guest_list)