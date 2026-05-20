def get_largest_prime_factor(n):
    d = 2
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            temp //= d
        else:
            d += 1
    return temp

number = 600851475143 
result = get_largest_prime_factor(number)
print(result)