#syntax:
#s={for item in iterable}

s1= {x for x in range(1,5)}
print(s1)

print(type(s1))

s2={x**2 for x in [-2,-1,0,1,2]}
print(s2) # it only displays distinct elements 

s3={x.lower() for x in 'India'}
print(s3) # it again discards duplicates {'i', 'd', 'a', 'n'}

s4 = {}
print(s4)

print(set())

# it will discard duplicates even in this case
num=set([1,2,3,4,2,3,4,3,2])
print(len(num)) # 4