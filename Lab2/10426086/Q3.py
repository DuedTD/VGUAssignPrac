def card_orders(n):
    if(n <= 1): return 1
    return n * card_orders(n-1)

def run_tests():
    # 0!
    assert card_orders(0) == 1
    # 1!
    assert card_orders(1) == 1
    # 2!
    assert card_orders(2) == 2
    # 6!
    assert card_orders(6) == 720
    # 3!
    assert card_orders(3) == 6
    # 12!
    assert card_orders(12) == 479001600

if __name__ == "__main__":
    run_tests()
    q = int(input())
    for i in range(q):
        n = int(input())
        print(card_orders(n))