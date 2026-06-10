count = 0
num = 1

while count < 10001:
    num += 1
    prime = True

    i = 2
    while i * i <= num:
        if num % i == 0:
            prime = False
            break
        i += 1

    if prime:
        count += 1

print(num)
