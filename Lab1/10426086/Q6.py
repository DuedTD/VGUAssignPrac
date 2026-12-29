s = input()

cnt = 0
strk = 1
# IF C we increase the strk val by one, meaning we move the second correct streak
# then if C again we will go the res add 10 multiply the streak
for i in s:
    if(i == 'C'):
        cnt += 10 * strk
        strk += 1
    else:
        strk = 1
print(cnt)