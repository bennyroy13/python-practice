# Python weight Converter

weight = float(input("Enter your Weight: "))
unit = input("kilogram or Pound? (K or L): ")

if unit == "K":
    weight = weight * 2.205
    unit = "Lbs"
elif unit == "L":
    weight =weight / 2.205
    unit = "kgs"
else:
    print(f'{unit} was not valid')

print(f"your weight is {weight} {unit}")


