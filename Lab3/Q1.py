def tally(str:str):
    clean = str.strip()
    l = clean.split()

    vote = {}

    for i in l:
        low = i.lower()
        vote[low] = vote.get(low, 0) + 1

    return vote

def winner(str: str):
    list =  tally(str)
    res = ""
    count = 0
    
    for i in sorted(list):
        v = list.get(i, 0)
        if(v > count):
            count = v
            res = i
    #print((res, count) if res != "" else None )
    return (res, count) if res != "" else None  

def run_tests():
    #Mixed Letter Cases and extra spaces
    assert(tally("bLuE  GreeN      RED    ORANGE")) == {"blue": 1, "green": 1, "red": 1, "orange": 1}
    #Clear winner
    assert(winner("blue BLUE Blue Red RED red GREEN gReen green GREEN")) == ("green", 4)
    #Tie
    assert(winner("blue BLUE Blue Red RED red GREEN gReen green")) == ("blue", 3)
    #Empty
    assert(winner("")) == None
    #One word
    assert(winner("Blue")) == ("blue", 1)
    #Only spaces
    assert(winner("              ")) == None
    #Normal Test
    assert(winner("red blue green green GREEN")) == ("green", 3)

if __name__ == "__main__":
    #run_tests()
    res = winner(input())
    print(" ".join(str(x) for x in res) if not res is None else "NONE")