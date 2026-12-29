class Duration:
    def __init__(self, hours, minutes):
        self._total_minutes = 60 * hours + minutes

    def hours(self):
        return self._total_minutes // 60

    def minutes(self):
        return self._total_minutes % 60

    def __add__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return Duration(self.hours() + other.hours(), self.minutes() + other.minutes())
       
    def __eq__(self, other):
        if not isinstance(other, Duration):
            return False
        return other._total_minutes == self._total_minutes

    def __lt__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self._total_minutes < other._total_minutes
        
    def __str__(self):
        return f"{self.hours()}h {self.minutes():02d}m"

def total_duration(durations):
    res = Duration(0,0)
    for i in durations:
        res = res + i

    return res

def run_tests():
    assert str(Duration(0, 90)) == "1h 30m"

    ab = [Duration(0, 75), Duration(0,100)]
    prev_ab = list(ab)
    assert(total_duration(ab)) == Duration(0, 175)
    assert (prev_ab == ab) == True
    assert ab[0] == Duration(0, 75) and ab[1] == Duration(0, 100)

    assert (Duration(0, 90) == 90) == False

    assert (Duration(0, 90) < Duration(0, 90)) == False

    assert (Duration(0, 90) < Duration(0, 91)) == True

    assert (Duration(0, 90) < Duration(0, 89)) == False

    assert str(Duration(10, 5)) == "10h 05m"

    prev = []
    cur = []
    assert (total_duration(cur)) == Duration(0,0)
    assert prev == cur


if __name__ == "__main__":
    run_tests()

    inp = input()
    tar = input().strip().split(":")

    durations = []

    target = Duration(int(tar[0]), int(tar[1]))

    for item in inp.split():
        dur = item.strip().split(":")
        durations.append(Duration(int(dur[0]), int(dur[1])))

    total = total_duration(durations)
    print(total)

    
    if(total == target):
        print("EQUAL")
    else:
        print("UNDER" if total < target else "OVER")