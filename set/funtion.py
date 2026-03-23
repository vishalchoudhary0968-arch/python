
# def remove_duplicates(input_list):
#     unique_set = set(input_list)
#     unique_list = list(unique_set)
#     return unique_list
# my_list = [1, 2, 2, 3, 4, 4, 5]
# result = remove_duplicates(my_list)
# print(result)




def remove_duplicates(my_list):
    # new_set = set()
    unique_list = []
    for item in my_list:
        # if item not in new_set:
            unique_list.append(item)
            # new_set.add(item)
    return unique_list

value_list = [1,2,1,1,2,4,5,6,7,8]
result = remove_duplicates(value_list)
print(result)
