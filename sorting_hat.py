
#Sorting Hat of Harry Potter
#It Sorts On The Basis Of What Answer You Choose

gryffindor = 0
hufflepuff = 0
ravenclaw = 0
slytherin = 0

print('===============')
print('The Sorting Hat')
print('===============')

# Question 1
# If answer is equal to 1, Gryffindor and Ravenclaw both get a +1.
# Else if answer is equal to 2, Hufflepuff and Slytherin both get a +1.
# Else, output the message "Wrong input."

print('Q1) Do you like Dawn or Dusk?')

print('  1) Dawn')
print('  2) Dusk')

answer = int(input('Enter answer (1-2): '))

if answer == 1:
    gryffindor = gryffindor + 1
    ravenclaw = ravenclaw + 1
elif answer == 2:
    hufflepuff = hufflepuff + 1
    slytherin = slytherin + 1
else:
    print('Wrong input.')

# Question 2
#If the answer is 1, Hufflepuff +2.
#Else if answer is 2, Slytherin +2.
#Else if answer is 3, Ravenclaw +2.
#Else if answer is 4, Gryffindor +2.
#Else, output the message "Wrong input."

print("\nQ2) When I'm dead, I want people to remember me as:")

print('  1) The Good')
print('  2) The Great')
print('  3) The Wise')
print('  4) The Bold')

answer = int(input('Enter your answer (1-4): '))

if answer == 1:
    hufflepuff = hufflepuff + 2
elif answer == 2:
    slytherin = slytherin + 2
elif answer == 3:
    ravenclaw = ravenclaw + 2
elif answer == 4:
    gryffindor = gryffindor + 2
else:
    print('Wrong input.')

# Question 3
#If the answer is 1, Slytherin +4.
#Else if the answer is 2, Hufflepuff +4.
#Else if the answer is 3, Ravenclaw +4.
#Else if the answer is 4, Gryffindor +4.
#Else, output "Wrong input."

print('\nQ3) Which kind of instrument most pleases your ear?')

print('  1) The violin')
print('  2) The trumpet')
print('  3) The piano')
print('  4) The drum')

answer = int(input('Enter your answer (1-4): '))

if answer == 1:
    slytherin = slytherin + 4
elif answer == 2:
    hufflepuff = hufflepuff + 4
elif answer == 3:
    ravenclaw = ravenclaw + 4
elif answer == 4:
    gryffindor = gryffindor + 4
else:
    print('Wrong input.')

#The Part From Where It Decides On Points That You Belong To Which House

if gryffindor >= ravenclaw and gryffindor >= hufflepuff and gryffindor >= slytherin:
    print('🦁 Gryffindor!')
elif ravenclaw >= hufflepuff and ravenclaw >= slytherin:
    print('🦅 Ravenclaw!')
elif hufflepuff >= slytherin:
    print('🦡 Hufflepuff!')
else:
    print('🐍 Slytherin!')