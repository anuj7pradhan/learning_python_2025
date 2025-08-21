# listComprehension -> When we want to make a nnew list froim items of an existing list.

fruits = ["Apple","Mango","Papaya","Banana"]

# List comprehen=sive
new_fruits = [fruit for fruit in fruits if "n" in fruit]
print(new_fruits)

# Copy a list
new_fruits = fruits.copy()
print(new_fruits)
new_fruits = fruits + new_fruits
print(new_fruits)


