n = int(input('choose your number: '))
is_prime_num = True

if n <= 1:
    is_prime_num = False
elif n == 2:
    is_prime_num = True
elif n % 2 == 0:
    is_prime_num = False
else:
    divisor_count = 0
    for i in range (3, int(n**0.5) + 1, 2):
        if n % i == 0:
            divisor_count += 1
    if divisor_count > 0:
        is_prime_num = False
if is_prime_num:
    print(n, 'is the prime number')
else:
    print(n, 'is NOT prime number')