# A list of temperatures in Celsius
celsius_temps = [0, 10, 25, 30, -5, 100]

# Use map() with a lambda function to convert each Celsius temperature to Fahrenheit
# The lambda function takes one argument 'c' (for Celsius) and returns the Fahrenheit equivalent
fahrenheit_temps = list(map(lambda c: (c * 9/5) + 32, celsius_temps))

# Print the original and converted lists
print("Celsius Temperatures:", celsius_temps)
print("Fahrenheit Temperatures:", fahrenheit_temps)