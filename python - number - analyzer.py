# Number Analyzer Project

# Ask user how many numbers they'd like to enter
num = int(input("How many numbers do you want to enter?: "))
# Create new list to store user numbers
numbers = []
# Loop N times and store in numbers list
for n in range(num):
    amount = int(input("Enter a number?: "))
    numbers.append(amount)
# Print numbers list
print(numbers)
print(f"Largest number: {max(numbers)}")
print(f"Smallest number: {min(numbers)}")
print(f"Sum of numbers: {sum(numbers)}")
# Average calculation
average = sum(numbers) / len(numbers)
print(f"Average of numbers: {average}")

# Calculate how many positives, negatives and zero's there are
positive = 0
negative = 0
zero = 0

for num in numbers:
    if num > 0:
        positive += 1
    
    elif num < 0:
        negative += 1

    else:
        zero += 1

# Evens and Odds
even_nums = []
odd_nums = []
# Loop through numbers list to determine odds and evens
for n in numbers:
    if n % 2 == 0:
        even_nums.append(n)

    else:
        odd_nums.append(n)

# Outputs
print(f"Positive numbers: {positive}")
print(f"Negative numbers: {negative}")
print(f"Zero numbers: {zero}")
print(f"Even numbers: {even_nums}")
print(f"Odd numbers: {odd_nums}")

print("Running from my Codespace!")