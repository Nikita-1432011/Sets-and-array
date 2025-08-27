import array
array_num = array.array('i',[1,3,5,4,3,2,3,4])
print("original array: "+str(array_num))
print("Number of occurrences of 3 in the array:")
(array_num.count(3))
array_num.reverse()
print("reverse. the order of the array is:")
print(str(array_num))
