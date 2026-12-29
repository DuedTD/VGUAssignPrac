def matches_divisor_sum(n):
    if (n <= 1): return 0
    
    z = 1
    i = 2
    while(i * i <= n):
        if(n % i == 0):
            z += i
            if(n/i != i):
                z += n/i
        i+=1

    return (1 if z == n else 0)

def run_tests():
    # n = 1
    assert matches_divisor_sum(1) == 0
    # a prime
    assert matches_divisor_sum(7) == 0
    # a square in this case 4^2 = 16
    assert matches_divisor_sum(4**2) == 0
    # a number with total divisor greater than itself Eg.12
    assert matches_divisor_sum(12) == 0
    # totalDivisor(a) = b totalDivisor(b) = a
    assert matches_divisor_sum(220) == 0
    assert matches_divisor_sum(284) == 0


if __name__ == "__main__":
    run_tests()
    q = int(input())
    for i in range(q):
        n = int(input())
        print(matches_divisor_sum(n))