numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# Using a list comprehension to filter and transform data
doubled_evens = [num * 6 for num in numbers if num % 2 == 0]

print(f"Original: {numbers}")
print(f"Doubled Evens: {doubled_evens}")
