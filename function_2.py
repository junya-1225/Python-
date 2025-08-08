def posi_nega_zero(n):
    if n > 0:
        print(n,"は正の整数です")
    elif n < 0:
        print(n,"は負の整数です")
    else:
        print(n,"はゼロです")

posi_nega_zero(-0.1)
posi_nega_zero(0)
posi_nega_zero(500)
