# add , update, copy() 
# pop , discard, remove anc clear

s1 = {10,20,30,40,50}
s1.add(60)
print(s1)
print(len(s1))
#s1.add(70,80) # TypeError: set.add() takes exactly one argument (2 given)
print(s1)

s1.update((199,200))
print(s1)

s1.update('ruby')
print(s1)

s2 = s1.copy()
print(s2)

s1.pop()
print(s1)

s1.discard(199)
print(s1)

s1.discard(299)
print(s1)

#KeyError: 70
# s1.remove(70)
# print(s1)


#s1.remove(20,30) # two elements cannot be removed

s2= {10,20,(30,40),50,60}
s2.remove((30,40))
print(s2)

s2.clear()
print(s2)