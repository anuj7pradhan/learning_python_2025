#removing elements from a list

# remove() -> remove() function just removes the item from any indexes
#pop() ->pop() function removes form the index

fruits = ["Apple","Mango","Papaya","Banana"]
print(fruits)
fruits.remove("Apple")
print(fruits)

fruits.pop(2)
print(fruits)

fruits.pop()
print(fruits)


# Changing item in a list
    # At an index
    # In a range

list = [10,20,30,40,50,60]
list[1] = 100   #Update the 1 index
print(list)

list[1:5]=[300] # Updated the values from 1:5 with 300
print(list)

# Sorting a list
    #Ascending
    #Descending
# By Default ascending order
list.sort()
print(list)

# Descending order
list.sort(reverse=True)
print(list)
list.reverse()
print(list)