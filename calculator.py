def calculator():   
  num1 = float(input("Enter First number :"))
  operator = input("Enter operator : ")
  num2 = float(input("Enter Second number : "))
  if operator == "+":
    print("Result : ", num1 + num2)
  elif operator == "-":
    print("Result : " , num1 - num2)
  elif operator == "*":
    print("Result : " , num1 * num2)
  elif operator == "/":
    if num2 != 0 :   # Before division, the program checks that the second number is not zero because dividing by zero causes an error
      print("Result : ", num1 /num2)
    else: 
      print("Cannot divide by Zero.")

  else:
    print("Invalid operator")

calculator()

