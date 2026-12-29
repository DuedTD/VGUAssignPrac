def lend_items(shelf, request):
    res = (dict(shelf), [])
    for id, val in request:
        q = res[0].get(id, -1)

        if(q >= val and q != -1):
            res[0][id] = q - val
        else:
            res[1].append((id, val))

    return res

if __name__ == "__main__":
    n = int(input())
    shelf = {}
    for i in range(n):
        strz = input().split()
        id = strz[0]
        val = int(strz[1])
        shelf[id] = val

    m = int(input())
    req = []
    for i in range(m):
        strz = input().split()
        id = strz[0]
        val = int(strz[1])
        req.append((id, val))
        #(remain, ref)

    res = lend_items(shelf, req)

    for id, val in res[0].items():
        print(f"{id} {val}")

    print("REFUSED")
    for ref in res[1]:
        print(f"{ref[0]} {ref[1]}")