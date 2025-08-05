# 1. Create an empty list
my_list = []
# 2. Append elements to the list: 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# 3. Insert 15 at the second position (index 1)
my_list.insert(1, 15)

# 4. Extend with another list (50, 60, 70)
my_list.extend([50, 60, 70])

# 5. Remove the last element from the list
my_list.pop()

# 6. sort the list in ascending order
my_list.sort()

# 7. Find and print the index value of 30 in the list
index_of_30 = my_list.index(30)
print("The index of 30 in my_list:", index_of_30)