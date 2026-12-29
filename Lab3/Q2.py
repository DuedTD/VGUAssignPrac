def playlist_overlap(first:str,second:str):
    p1 = set(first.strip().split())
    
    p2 = set(second.strip().split())
    #print(p1,p2)
    uni = sorted(p1.intersection(p2))
    o1 = sorted(p1 - p2)
    o2 = sorted(p2 - p1)
    res = (uni, o1, o2)
    #print(res)
    return res

def run_tests():
    #Repeat Playlist
    assert(playlist_overlap("t1 t1 t1 t1 t1 t1", "t2 t1 t1 t3 t4")) == (["t1"], [], ["t2","t3","t4"])
    #First Empty
    assert(playlist_overlap("", "t2 t3 t4 t5")) == ([], [], ["t2", "t3", "t4", "t5"])
    #Second Empty
    assert(playlist_overlap("t2 t3 t4 t5", "")) == ([], ["t2", "t3", "t4", "t5"], [])
    #Diff Order Same Code
    assert(playlist_overlap("t2 t1 t3", "t3 t2 t1")) == (["t1", "t2", "t3"], [], [])
    assert(playlist_overlap("t2 t1 t3 t4", "t4 t3 t2 t1")) == (["t1", "t2", "t3", "t4"], [], [])
    #No Common
    assert(playlist_overlap("t1 t2 t3 t4", "t5 t6 t7 t8")) == ([], ["t1", "t2", "t3", "t4"], ["t5", "t6", "t7", "t8"])

if __name__ == "__main__":
    run_tests()
    first = input()
    second = input()
    res = playlist_overlap(first, second)
    for i in res:
        print(" ".join(i) if i != [] else "-")