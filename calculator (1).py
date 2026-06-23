print("==== A Mini Calculator ====")
# take input from the user
value1 = float(input("Enter the number A :  "))
value2 = float(input("Enter the number B :  "))

# Take operator from the user
symbol = input("Choose operation (+,-,*,/): ")

# Checking operation 
if symbol =="*":
    result = value1 * value2
    print(f"{value1} X {value2} = {value1 * value2}")

elif symbol == "/":
    if value2 ==0:
        print("Undefine")
    else:
        result = value1 / value2
        print(f"{value1} % {value2} = {value1/value2}")

elif symbol =="+":
    result = value1 + value2
    print(f"{value1} + {value2} = {value1 + value2}")

elif symbol == "-":
      result = value1 - value2
      print(f"{value1} - {value2} = { value1 - value2}")

else:
    print("Invalid operator selected")
