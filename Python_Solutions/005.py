x = 20

while True:
    ok = True
    
    for i in range(1, 21):
        if x % i != 0:
            ok = False
            break
    
    if ok:
        print(x)
        break
    
    x += 20
