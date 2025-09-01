                      #index

'''
"del" - is keyword used for deleting elements from list using index and slicing

#syntax:  del list_name[index]
 index only delete one value from list

'''


'''
#write a program to find maximum item index in list

#write list
list = [10,40,50,204,505,5,0,404,9]
#formula to find maximum (max(variable) eg: max(a))
value = max(list)

#write syntax of index (eg:  a is list name : >>( a.index(a))
i = list.index(value)
#print list and 
print(f'list is: {list}')
print(f'index of maximum value is {i}')


# (variable_name).sort()   ---->use for sorting           [syntax is (variable_name).sort()]
list.sort()
#print
#print sorted maximum value  [syntax is {le(variable_name) - 1}]
print(f'sorted list is: {list}')
print(f'index of maximum value is {len(list) - 1}')

'''

# remove elements larger than a specific value from a list in python

#ask input
n = int(input("enter the size of list "))
#declare empty list
list = []      #[] - use for list
# write for statement
for i in range(n):  # we declared n while asking input
    value = int(input("Enter any value: "))
    list.append(value)      #variable_name.append()  use for adding values in list

value = int(input("Enter specific value "))  #greater than choosen value all other elements will remove from list
list.sort()    #use for sorting list element. syntax is (variable_name).sort()

i = list.index(value)
del list[i + 1:]
print(list)