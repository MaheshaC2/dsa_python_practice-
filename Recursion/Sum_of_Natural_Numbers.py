#Problem: Find the sum of natural numbers from 1 to N using recursion.
#Category: Recursion
#Time Complexity: O(N)
#Space Complexity:O(N)
def sum_n(n):
    
    if n == 0:
        return 0
    return n + sum_n(n-1)

n = int(input("Enter a number: "))
print("Sum =", sum_n(n))
