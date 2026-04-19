'''PROJECT : Unit Converter App (kg,cm,celcius,pound etc)'''

'''
1. show karo kon kon se unit hay jo convert kar sakte ho.  
2. user se select karwao 
3. use convert kardo 
4. like : kg --> pound =||= cm --> inches etc.
'''
def pound_to_kg(pound):
    kg = pound * 0.453592
    return f"{pound} Pounds = {kg} KG \n"

def cm_into_inches(cm):
    inches = cm * 0.3937
    return f"{cm} CM = {inches} Inches \n"

def Celsius_to_Fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return f"{celsius} Celcius = {fahrenheit} Fahrenheit \n"

def dollar_to_Pkr(dollar):
    Pkr = dollar / 0.0035
    round(Pkr,2)
    return f"{dollar} Dollars = {Pkr} Pkr\n"

while True:
  print("============================================")
  print("   <<< Welcome to Unit Converter App >>>")
  print("============================================")

  print("\nWhat You Want To Convert :")
  print("1. Pound to Kg \n2. cm to inches \n3. celcius to Farenhight \n4. Dollar to pkr")

  choice = input("\nEnter Your Choice here (like 1,2,3,4 or [5 For 'exit']) : ")

  if choice not in  ("1","2","3","4","5"):
    print("You Entered Invalid Option")
    continue
  
  if choice == "1":
    value1 = int(input("Enter The value of pound : "))
    print(pound_to_kg(value1))

  elif(choice == "2"):
    value2 = int(input("Enter CM Value To convert: "))
    print(cm_into_inches(value2))

  elif choice == "3":
    value3 = int(input("Enter Temperature in celsius : "))
    print(Celsius_to_Fahrenheit(value3))

  elif choice == "4":
    value4 = float(input("Enter Dollar & convert it-in pkr: "))
    print(dollar_to_Pkr(value4))    

  elif choice == "5":
        print(" Exiting the Converter. Thank you!")
        break 