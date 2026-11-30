# 1. Print all factors of a number

def print_factors(n):
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")

print_factors(12)
print()


# 2. Count even numbers in a range

def count_even(n, m):
    count = 0
    for i in range(n, m + 1):
        if i % 2 == 0:
            count += 1
    print(count)

count_even(1, 10)


# 3. Print all odd numbers from 1 to n

def print_odd(n):
    for i in range(1, n + 1):
        if i % 2 != 0:
            print(i, end=" ")

print_odd(10)
print()


# 4. Count numbers divisible by 2 and 3

def count_divisible(n, m):
    count2 = 0
    count3 = 0

    for i in range(n, m + 1):
        if i % 2 == 0:
            count2 += 1

        if i % 3 == 0:
            count3 += 1

    print("Divisible by 2:", count2)
    print("Divisible by 3:", count3)

count_divisible(1, 10)