def sc(s):
    res=[0]*26
    for i in s:
        res[ord(i)-ord('a')]+=1

    for i in range(26):
        if res==0:
            char=chr(i+ord('a'))
            return char

s=input();
print(sc(s))