total1 = 0

for i in range(1, 101) :
    i = i ** 2
    total1 += i

print(total1)

total2 = 0
for i in range(1, 101) :
    total2 += i

total2 = total2 ** 2
print(total2)

total = total2 - total1
print(total)
