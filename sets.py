# set
my_set = {1,2,3}
print(my_set)

# doing set of mixed datatypes
my_set = {1.0, "hello", (1,2,3)}
print(my_set)

# showing that set cannot have duplicates
my_set = {1,2,3,4,3,2}
print(my_set)

# we can make set from list
my_set = set([1,2,3,2])
print(my_set)

# we can remove a number from a set
num_set = ([0,1,2,3,4,5])
print(" this is the original set:")
print(num_set)
num_set.pop()
print("after removing a number from the set:")