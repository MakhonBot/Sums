num = input("Enter numbers separated by spaces... ")

num_list = list(map(float, num.split()))

suma = sum(num_list)

print("The sum of the numbers is...", suma)