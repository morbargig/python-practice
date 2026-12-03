# Working examples for Lesson 01.
# These numbers are not the exercise tests.
# Run: python curriculum/modules/py.l01-variables-io/examples.py

# print writes a line.
print("Hello, Python")

# A variable keeps a value.
name = "Ada"
print("Hello, " + name)

# int() turns a string into an integer.
first = int("8")
second = int("3")
print(first + second)

age = 17
print(age + 1)

length = 4
width = 6
print(length * width)

minutes = 2
print(minutes * 60)

# 4000 seconds is 1 hour, 6 minutes, and 40 seconds.
total_seconds = 4000
hours = total_seconds // 3600
left = total_seconds % 3600
mins = left // 60
secs = left % 60
print(hours, mins, secs)

# Two items: 8 * 2 + 4 * 4 = 32.
price_one = 8
count_one = 2
price_two = 4
count_two = 4
print(price_one * count_one + price_two * count_two)

# The average of 4, 5, and 6 is 5.00.
a = 4
b = 5
c = 6
average = (a + b + c) / 3
print(f"{average:.2f}")

# Change is 80 - 37 = 43. Coins: 4 of 10, 0 of 5, and 3 of 1.
payment = 80
price = 37
change = payment - price
tens = change // 10
left_change = change % 10
fives = left_change // 5
ones = left_change % 5
print(tens)
print(fives)
print(ones)
