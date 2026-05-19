a = 1
b = 2
fib = [1, 2]
total = 2

while b < 4000000:
    c = a + b
    a = b
    b = c
    if c % 2 == 0 :
        fib.append(c)
        total += c

print(fib)
print(total)