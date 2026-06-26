t=(1,0,0,0,1,1,0)
a=0
s=0
r=0
d=len(t)
while a<d:
    b=t[a]
    if b==0:
     s+=1
    else:
      r+=1  
    a+=1
if s>r:
    print("The weather is sunny.")
elif r>s:
    print("The weather is rainy.")
else:
    print("The weather is both rainy and sunny.")