#function to calculate factorail
def factorial(n):

    fact = 1 #Initialize factorial with 1 
    for i in range(1, n + 1):
        fact = fact * i

        return fact
print("Factorial =", factorial(3))