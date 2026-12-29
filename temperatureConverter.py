"""
    Project: Temperature Converter

"""

celsius = 25
fahrenheit = 50

fahrenheit1 = celsius * 9 / 5 + 32 # Converting from Celsius to Fahrenheit
kelvin = celsius + 273.15 # Converting from Celsius to Kelvin
celsius1 = (fahrenheit1 - 32) * 5 / 9 # Converting from Fahrenheit to Celsius
celsius2 = (fahrenheit - 32) * 5 / 9 # How many degrees Celsius is 50°F ?

print(round(fahrenheit1))
print(kelvin)
print(round(celsius1))
print(round(celsius2)) # 50°F = 10 degrees Celsius

