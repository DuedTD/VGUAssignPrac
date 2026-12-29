p = input()
t = input()

l, r = 0, 0

while(l < len(t)): #Two pointers
    if(r == len(p)): break

    if(t[l] == p[r]): #Check if character in t = character in p
        r+=1    #+1 if True (like pushing to the next character in the p order)
    l+=1
print("YES" if r == len(p) else "NO")