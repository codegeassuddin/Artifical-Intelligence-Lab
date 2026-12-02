#Experiment 1: Addition and Multiplication of Two Numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

addition = num1 + num2
multiplication = num1 * num2

print("Addition =", addition)
print("Multiplication =", multiplication)



#Experiment 2: Sum of List Elements
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Using built-in function
total = sum(numbers)

print("The list is:", numbers)
print("Sum using built-in function =", total)

# Using loop
total = 0

for val in numbers:
    total = total + val

print("Sum using loop =", total)




#Experiment 3: Find Largest and Smallest Numbers in a List
numbers = [15, -3, 8, 45, 23, -1, 5, 60, 12, 2, 120]

# Using built-in functions
largest = max(numbers)
smallest = min(numbers)

print("Largest number =", largest)
print("Smallest number =", smallest)

# Using loop
largest = numbers[0]
smallest = numbers[0]

for val in numbers:
    if val > largest:
        largest = val

    if val < smallest:
        smallest = val

print("Largest number =", largest)
print("Smallest number =", smallest)


#Experiment 4: Count the Number of Elements in a List
numbers = [15, -3, 8, 45, 23, -1, 5, 60, 12, 2, 120]

# Using built-in function
count = len(numbers)

print("The list is:", numbers)
print("Number of elements =", count)

# Using loop
count = 0

for val in numbers:
    count = count + 1

print("Number of elements =", count)


#Experiment 5: Search an Element in a List
numbers = [10, 20, 30, 40, 50]

search = int(input("Enter a number to search: "))

for i in range(len(numbers)):
    if numbers[i] == search:
        print("The element is present at index", i)
        break
else:
    print("The element is not present in the list.")


#Experiment 6: Reverse a List
numbers = [10, 20, 30, 40, 50]

print("Original list:", numbers)

# Using slicing
reversed_list = numbers[::-1]

print("Reversed list:", reversed_list)

# Using loop
reversed_list = []

for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])

print("Reversed list:", reversed_list)


#Experiment 7: Union and Intersection of Two Lists
list1 = [4, 2, 3, 5, 1, 9]
list2 = [4, 5, 6, 1, 7, 8]

set1 = set(list1)
set2 = set(list2)

# Using set functions
union_res = set1.union(set2)
intersection_res = set1.intersection(set2)

print("First list:", list1)
print("Second list:", list2)

print("Union =", union_res)
print("Intersection =", intersection_res)

# Manual intersection
man_int = []

for num in list1:
    if num in list2 and num not in man_int:
        man_int.append(num)

# Manual union
man_union = []

for num in list1 + list2:
    if num not in man_union:
        man_union.append(num)

print("Manual Intersection =", man_int)
print("Manual Union =", man_union)



#Experiment 8: Find GCD of Two Numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

a = num1
b = num2

while b != 0:
    remainder = a % b
    a = b
    b = remainder

print("GCD =", a)




#Experiment 9: Check Even or Odd Number
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is an Even number.")
else:
    print(number, "is an Odd number.")
