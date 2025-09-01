                #remove(value)

# the method to remove any value from list

#ques:  write a program to remove common element from 2 list

#write list 1

list1 = [1,2,2,3,4,5,5]
#list 2
list2 = [5,6,7,2,8,9,10]

# 2 elements 
s1 = set(list1)
s2 = set(list2)

# 3rd element, to check from two lists

s3 = s1.intersection(s2)    #use to check elements from 2 lists
print(s3)

#write for statement

for value in s3:
    list1.remove(value)
    list2.remove(value)

print(list1, list2, sep = "\n")


