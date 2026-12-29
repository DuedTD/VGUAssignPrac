class LoyaltyCard:
    shop_name = "BeanSpot"

    def __init__(self, holder, points=0):
        self.holder = holder
        self.points = points

    def earn(self, amount):
        if amount > 0: self.points += amount
        return self.points

    def redeem(self, cost):
        if 0 < cost <= self.points:
            self.points -= cost
            return True
        return False

    def tier(self):
        if self.points >= 500:
            return "Gold"
        if self.points >= 200:
            return "Silver"
        return "Bronze"

    def __str__(self):
        return f"{self.holder} ({self.shop_name}) - {self.tier()}: {self.points} pts"

def run_tests():
    assert LoyaltyCard.shop_name == "BeanSpot"
    assert LoyaltyCard("Dued").shop_name == "BeanSpot"

    assert LoyaltyCard("Minh", 120).earn(-100) == 120

    assert LoyaltyCard("Test1").points == 0

    assert LoyaltyCard("Test2", 200).redeem(200) == True

    assert LoyaltyCard("Test3", 100).redeem(101) == False

    assert LoyaltyCard("Test4", 199).tier() == "Bronze"

    assert LoyaltyCard("Test5", 200).tier() == "Silver"

    assert LoyaltyCard("Test6", 500).tier() == "Gold"

    c = LoyaltyCard("Minh", 120)
    assert c.earn(100) == 220
    assert c.redeem(300) == False
    assert c.tier() == "Silver"
    assert str(c) == "Minh (BeanSpot) - Silver: 220 pts"

    
if __name__ == "__main__":
    run_tests()
    
    l1 = input().split()
    l2 = input().split()
    c = LoyaltyCard(holder=l1[0], points=int(l1[1]))

    failed = 0

    for k in l2:
        if (k[0] == '+'):
            val = int(k.lstrip("+"))
            c.earn(val)
        else:
            val = int(k.lstrip("-"))
            if not (c.redeem(val)):
                failed += 1

    c.tier()
    print(c)
    print(failed)