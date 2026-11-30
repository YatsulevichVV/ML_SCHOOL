r = int(input())
s = []
def harmonic_average(n, s):
    acc = 0 
    a = n
    while a != 0:
        acc += 1/(s[n-a])
        a -= 1
        e = n / acc
    print(round(e, 3))
for i in range(r):
    o = int(input())
    s.append(o)
harmonic_average(r, s)