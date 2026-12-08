t1= (1,2,3,4,5,6)

print(type(t1))
print(t1)

t2=tuple([1,2,3,4,5,6])
print(type(t2))
print(t2)

t3= tuple('python')
print(type(t3))
print(t3)

t4 = tuple(range(1,4))
print(type(t4))
print(t4)

t5 =()
print(type(t5))

t6=(3)
print(type(t6))

t7=(3,)
print(type(t7))

t8=10,11,12,13,14
print(type(t8))
for x in t8:
    print(x)

print()
print(t8[1]) #11
print(t8[-5]) #10
t8[2]=100 # collapses with an error as tuples are immutable
#TypeError: 'tuple' object does not support item assignment