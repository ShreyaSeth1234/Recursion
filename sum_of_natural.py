def sum(n):
    if n==1:
        return 1
    else:
        return sum(n-1)+n

n=int(input("digit"))
print(sum(n))



# def print_numbers(n): 
#     # Base case
#     if n == 0:
#         return
#     # Recursive call for smaller problem
#     print_numbers(n - 1)
#     # Print current number after recursive call
#     print(n)

# # Example
# n = int(input("Enter a number: "))
# print_numbers(n)
