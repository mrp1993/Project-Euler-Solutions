def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

largest = 0

for i in range(999, 99, -1):
    for j in range(999, i - 1, -1):
        product = i * j
        if product <= largest:
            break
        if is_palindrome(product):
            largest = product

print(largest)
