num1=float(input("Enter  the first number: "))
num2=float(input("Enter the second number: "))

addition=round(num1+num2, 2)
subtraction=round(num1-num2, 2)
multiplication=round(num1*num2, 2)

print("\n=====Calculator Result=====")
print(f"Addition:    {addition}")
print(f"Subtraction:     {subtraction}")
print(f"Multiplication:   {multiplication} ")
if num2  !=0:
  division=round(num1 / num2, 2)
  floor_division=round(num1 // num2, 2)
  modulus= round(num1 % num2, 2)

  print(f"Division:  {division}")
  print(f"Floor Division:  {floor_division}")
  print(f"Modulus    {modulus}")
else:
  print("Division:   Cannot divide by zero.")
  print("Floor Division    Cannot divide by zero")
  print("Modulus    Cannot divide by zero")   

  kilometers=float(input("How many kilometers do you want to drive? "))
  petrol_price=float(input("enter petrol price per litre:  R"))

  liters_needed =kilometers/10

  total_cost =liters_needed * petrol_price

  print("fuel needed:", liters_needed,  "liters")
  print("Total travel cost: R", round(total_cost, 2))