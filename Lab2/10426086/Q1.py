def reference_sum(n):
    z = 0
    while n > 0:
        z += n % 10
        n //= 10
    return z

def run_tests():
    # Check digit sum of a single-digit number
    assert reference_sum(5) == 5
    # n = 0
    assert reference_sum(0) == 0
    # Digit sum of a multi-digit number with inner zeros
    assert reference_sum(5082) == 15
    # Trailing zeros
    assert reference_sum(70000) == 7
    # Multi-digit sequence
    assert reference_sum(12345) == 15
    # Maximum upper bound value
    assert reference_sum(999999999) == 81

if __name__ == "__main__":
    run_tests()
    q = int(input())
    for i in range(q):
        n = int(input())
        print(reference_sum(n))