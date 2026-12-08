#Sets
# collection of elements
# distinct elements
# heterogenous
# unordered
# no indexing, no slicing on sets. Sets are unordered

#UNORDERED COLLECTION OF DISTINCT HETROGENOUS ELEMENTS PLUS ITS MUTABLE

s1 = {1,2,3,4,5,6} # output: {1, 2, 3, 4, 5, 6}

s2={1,1,2,2,3,4,5} # output: {1, 2, 3, 4, 5}

print(s1)
print(s2)

s3 = set([1,2,3,4,5]) #output: {1, 2, 3, 4, 5}

print(s3)

s4= set('python') #output: {'p', 'h', 'o', 'y', 't', 'n'}
print(s4)

s5 = {}
print(type(s5)) # output: <class 'dict'> at least one element needs to be present. Empty flower bracket is not a set
# whenever there is nothing in between the flower brackets python thinks that it is a dictionary and not a set

s6 = {10,20,30,40,50}

for x in s6:
    print(x)
    #output:
    # 50
    # 20
    # 40
    # 10
    # 30

#Sets are mutable
s6= s6.add(100)
print(s6)

S7= {1,2,3,4,5}
S7.add('Hello')
S7.add((100,200,300))
print(S7);
S7.remove('Hello')
S7.remove((100,200,300)) # CANNOT DO THIS: S7.remove((300))
print(S7)