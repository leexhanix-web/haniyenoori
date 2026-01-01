even = 0
zero = 0
prime = 0
for i in range(5):
    row = list(map(int, input().split()))
    for x in row:
        if x == 0:
            zero += 1
        if x != 0 and x % 2 == 0:
            even += 1
        if x > 1:
            is_prime = True
            for j in range(2, x):
                if x % j == 0:
                    is_prime = False
            if is_prime:
                prime += 1
print(even)
print(zero)
print(prime)
