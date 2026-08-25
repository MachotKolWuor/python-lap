from utils import square, is_even,celsius_to_fahrenheit
number = float(input("Enter a number:"))
print("square:", square(number))
if is_even(number):
    print("Even")
else:
    print("Odd")
print("fahrenheit:", celsius_to_fahrenheit(number))
from utils import greet
print(great("Melvin"))