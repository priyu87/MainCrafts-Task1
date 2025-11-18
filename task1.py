# 1. Sum of Two Numbers
a = 10
b = 20
print("1. Sum of Two Numbers:")
print("Sum =", a + b)
print()


# 2. Odd or Even Checker
n = 17
print("2. Odd or Even Checker:")
print(n, "is Even" if n % 2 == 0 else "is Odd")
print()


# 3. Factorial Calculation
num = 5
fact = 1
for i in range(1, num + 1):
    fact *= i

print("3. Factorial Calculation:")
print("Factorial of", num, "=", fact)
print()


# 4. Fibonacci Sequence
fib_n = 15
a, b = 0, 1
fib_list = []

for i in range(fib_n):
    fib_list.append(a)
    a, b = b, a + b

print("4. Fibonacci Sequence:")
print(fib_list)
print()


# 5. String Reverse
s = "MainCrafts"
rev = s[::-1]

print("5. String Reverse:")
print("Original:", s)
print("Reversed:", rev)
print()


# 6. Palindrome Check
word = "malayalam"
is_palindrome = word == word[::-1]

print("6. Palindrome Check:")
print(word, "is Palindrome" if is_palindrome else "is NOT Palindrome")
print()


# 7. Leap Year Check
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

print("7. Leap Year Check:")
print(year, "is a Leap Year" if is_leap else "is NOT a Leap Year")
print()


# 8. Armstrong Number
num = 153
digits = len(str(num))
temp = num
arm_sum = 0

while temp > 0:
    digit = temp % 10
    arm_sum += digit ** digits
    temp //= 10

print("8. Armstrong Number:")
print(num, "is Armstrong Number" if arm_sum == num else "is NOT Armstrong Number")
