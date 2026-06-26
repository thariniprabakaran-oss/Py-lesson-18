#Create a turple w/ diff data types
turplx=("turple", False,3.2,3)
print(turplx)

#Create a turple
turplx=(2,4,6,8,190,12)
print(turplx)

#turples are immutable, so u cannot add new elements
#USing merge of turples w/ + opeator u can add new elements and it'll create a new turple
turplx=turplx+(9,)
print(turplx)

turle1=(50,100,70,50)
print(turle1.count(50))

#create a turple
turplx=(2,4,6,8,13,3,6,4,67,4,4,77778,45,76,8776,35)
#Use turple[start:stop]Start-nclusive,syop-exclusive
_slice=turplx[3:5]
print(_slice)
#If start not specified, start from begining
_slice=turplx[:6]
print(_slice)