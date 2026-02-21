weight = input('Enter your weight: ')
unit= input('(K)g or (L)bs? ')
if unit.upper()== "K":
    conversion1 = float(weight) * 2.205
    print('Your weight in Lbs: ' + str(conversion1))

if unit.upper()== "L":
    conversion2 = float(weight) / 2.205
    print("Your weight in Kg: " + str(conversion2))




    
