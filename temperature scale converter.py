scale=(input("Enter the scale you want to convert from (C/F): ")).upper()
if scale=="C":
    celsius=float(input("Enter the temperature in Celsius: "))
    fahrenheit=(celsius*9/5)+32
    print(f"{celsius}°C is equal to {fahrenheit}°F")
if scale=="F":
    fahrenheit=float(input("Enter the temperature in Fahrenheit: "))
    celsius=(fahrenheit-32)*5/9
    print(f"{fahrenheit}°F is equal to {celsius}°C")