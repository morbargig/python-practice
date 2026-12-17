# Working examples for Lesson 01.
# These numbers are not the exercise tests.
# Run: python practices/01-python-basics/examples.py
#
# 4000 seconds, shown as a diagram in the study guide:
#   hours   = 4000 // 3600 = 1
#   left    = 4000 %  3600 = 400
#   minutes =  400 //   60 = 6
#   seconds =  400 %    60 = 40
#
# Change for price 37 and payment 80:
#   change = 43
#   coins of 10 = 4, left = 3
#   coins of 5 = 0, left = 3
#   coins of 1 = 3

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
print("hours", hours)
print("minutes", mins)
print("seconds", secs)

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
print("tens", tens)
print("fives", fives)
print("ones", ones)
