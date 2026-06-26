def palindrome(r):
    e=len(r)-1
    s=0
    while (s<e):
        if(r[s]!=r[e]):
            return False
        s+=1
        e-=1
    return True

r=(1,2,3,4,2,1)
if (palindrome(r)):
    print("The turple is flip flop")
else:
    print("The turple is not flip flop")