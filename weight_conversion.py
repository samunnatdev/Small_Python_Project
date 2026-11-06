# Weight Conversion From Earth Weight To Another Planet's Weight

earth_weight = float(input('Enter your Earth Weight: '))

print('In Which Planet You Want To Convert Your Weight To:')
print('1. Mercury')   #0.38
print('2. Venus')     #0.91
print('3. Mars')      #0.38
print('4. Jupiter')   #2.53
print('5. Saturn')    #1.07
print('6. Uranus')    #0.89
print('7. Neptune')   #1.14

planet = int(input('Enter the planet number: '))

if planet == 1:
  weight = earth_weight * 0.38
  print(f'Your Mercury Weight is {weight}')
elif planet == 2:
  weight = earth_weight * 0.91
  print(f'Your Mercury Weight is {weight}')
elif planet == 3:
  weight = earth_weight * 0.38
  print(f'Your Mercury Weight is {weight}')
elif planet == 4:
  weight = earth_weight * 2.53
  print(f'Your Mercury Weight is {weight}')
elif planet == 5:
  weight = earth_weight * 1.07
  print(f'Your Mercury Weight is {weight}')
elif planet == 6:
  weight = earth_weight * 0.89
  print(f'Your Mercury Weight is {weight}')
elif planet == 7:
  weight = earth_weight * 1.14
  print(f'Your Mercury Weight is {weight}')
else:
  print('Invalid Number')


