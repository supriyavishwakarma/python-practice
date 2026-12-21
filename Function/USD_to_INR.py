# Function to convert USD into INR


def conver_currency(usd):
    rate = 90
    inr = usd * rate
    return inr

#Taking input
doller = float(input("Enter USD: "))

# funciton calling
result = conver_currency(doller)

#printing result

print("Amount in INR:", result)


