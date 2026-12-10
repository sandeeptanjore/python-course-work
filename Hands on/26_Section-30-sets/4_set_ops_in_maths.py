#SET OPERATIONS:
#UNION, 
# INTERSECTION,
# INTERSECTION_UPDATE
# DIFFERENCE
# DIFFERENCE_UPDATE
# SYMMETRIC_DIFFERENCE
# SYMMETRIC_DIFFERENCE_UPDATE

s1 = {1,2,3,5,7}
s2 ={9,10,11,5,7}

s3_union = s1.union(s2)
print('Union:', s3_union)

s4_intersection = s1.intersection(s2)
print('Intersection:',s4_intersection)

# s5_intersection_update = s1.intersection_update(s2)
# print('Intersection_Update:',s5_intersection_update)
# print(s1)
# print(s2)

s6_difference= s1.difference(s2)
print('Difference:', s6_difference)
# print('Difference:', s1)
# print('Difference:', s2)

s7_diff_update = s1.difference_update(s2)
print('Diff Update:', s1)
