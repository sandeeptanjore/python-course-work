l1=[1,2,3,4,5]
l2 =[[1,2],3,4,5]

shipments = [
    [120, 150, 180, 130, 170],  # North
    [200, 220, 190, 210, 230],  # South
    [90, 110, 100, 120, 80],    # East
    [160, 140, 175, 165, 180]   # West
]

l3= [[1,2,3,4,5],
     [3,4,5,6,7],
     [5,6,7,8,9]]

l4=[[1,2,[3,4]]]

# print(l3)
# print(l3[0]) #[1, 2, 3, 4, 5]
# print(l3[1]) # [3, 4, 5, 6, 7]
# print(l3[2]) # [5, 6, 7, 8, 9]

# print(l3[1][4]) # 7

print(shipments)
print(shipments[0])
print(shipments[1])
print(shipments[2])
print(shipments[3])

#now lets say you want 3rd element from West shipments i.e. output = 175
# We will approach it the following way

print(shipments[3][2]) #175
print(shipments[2][1]) #110

matrix_list=[[1,2,3,4], [3,5,7,9],[2,4,6,8],[4,3,2,1]]
print(matrix_list[2][3]) # prints 8 from [2,4,6,8]

# now say you want 2 from [4,3,2,1]
print(matrix_list[3][2]) # 2 which is correct 

products = [['Lux','Soap', 125],['CloseUp', 'Toothpaste',200],['Sunsilk','Shampoo',200], ['Fair & Lovely','Cream',250]]

print(products)

#say you want Face Cream how do we retirve it
print(products[3][0], products[3][2])