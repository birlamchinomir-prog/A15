def qiymat(a,b):
    if a < b:
        print(a)
    else:
        print(b)

qiymat(10,15)

#======================================================================================

def qiymat(a, b, c):
    if a <= b and a <= c:
        print(a)
    elif b <= a and b <= c:
        print(b)
    else:
        print(c)

# Funksiyani tekshirish:
qiymat(10, 15, 5)