# def min_mix(lst):
#      sort = lst.sort()
#      return sort(-1), sort(0)

# min_list = min_mix([4, 9, 2, 7, 5])  
# print (min_list)

# def min_mix(lst):
#      min_lst = lst[0]
#      max_lst = lst[0]
#      for i in lst:
#           if i > max_lst:
#                max_lst = i
#           if i < min_lst :
#                min_lst = i
#      return max_lst , min_lst
        
              
               

# min_list = min_mix([4, 9, 2, 7, 5])  
# print (min_list)



# def count_consonants(string):
#     count = 0
#     for i in string:
#         if i not in "aeiouAEIOU":
#             count += 1
#     return count    
# print(count_consonants("banana"))

# def merge_unique(lst1, lst2):
#    combined = lst1 + lst2
#    unique = set(combined)
#    return list(unique)
# print(merge_unique([1, 2, 3], [2, 3, 4]))


# def common_elements(lst1,lst2):
#     new_lst = []
#     for i in lst1:
#         for j in lst2:
#             if i == j:
#                 new_lst.append(i)
#     return new_lst
            

# print(common_elements([1, 2, 3], [2, 3, 4]) )


# def uppercase_list(lst):
#     result = []
#     for word in lst:
#         result.append(word.upper())
#     return result
# print(uppercase_list(["apple", "banana"]) )
   

# def squere_root(n):
#     number = n ** 0.5
#     if number == int(number):
#         return True
#     else:
#         return False

# print(squere_root(20))

# def flatten(lst):
#     result = []
#     for small_list in lst:        
#         for number in small_list: 
#             result.append(number)
#     return result
# print(flatten([[1, 2], [3, 4], [5]]) )
    

def most_frequent(lst):
    counts = {}
    for item in lst:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1

    # now find the key with the highest value
    best_item = None
    best_count = 0
    for key, value in counts.items():
        if value > best_count:
            best_count = value
            best_item = key

    return best_item

print(most_frequent([1, 2, 2, 3, 2, 4]) )



