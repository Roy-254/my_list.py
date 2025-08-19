my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)  # Will output: [10, 20, 30, 40]
my_list.insert(1,15)
print(my_list)  # Will output: [10, 15, 20, 30, 40]
list_2 = [50, 60, 70]
my_list.extend(list_2)
print(my_list)  # Will output: [10, 15, 20, 30, 40, 50, 60, 70]
my_list.remove(70)
print(my_list)  # Will output: [10, 15, 20, 30, 40, 50, 60]
my_list.sort()  
print(my_list)  # Will output: [10, 15, 20, 30, 40, 50, 60]
index = my_list.index(30)
print(f"The value 30 is at index {index}")  # Will output: The value 30 is at index 3