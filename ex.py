def divisors(n: int) -> list:
    divs = []
    for i in range(1, n + 1):   # loop from 1 up to n
        if n % i == 0:          # check if i divides n
            divs.append(i)      # if yes, append i to the list of divisors
    return divs

n = 12
print(divisors(n))  # Output: [1, 2, 3, 4, 6, 12]
