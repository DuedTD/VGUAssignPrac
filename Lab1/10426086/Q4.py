s = input()

cnt = 1
prev = s[0]
for i in range(1, len(s)):
    if(s[i] != prev):           #Check if the previous string is the same as the current character in the s string
        print(f"{prev}{cnt}", end="") #IF the s[i] is not equal to prev, print the prev later with the length the substring that has the same letters
        cnt = 1                 # Reset String length to 1, set the new prev character = s[i]
        prev = s[i]                     
    else: cnt +=1               #IF s[i] == prev: the length counter increases by 1
    
print(f"{prev}{cnt}", end="") #Print the final string prev and cnt
        