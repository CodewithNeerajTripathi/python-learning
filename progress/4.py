# def bubble_sort(lst):
#     n = len(lst)
#     for i in range(n):
#         for j in range(0, n - i - 1):
#             if lst[j] > lst[j + 1]:
#                 lst[j], lst[j + 1] = lst[j + 1], lst[j]
#     return lst

# def binary_search(arr, x):
#     low = 0
#     high = len(arr) - 1
#     while low <= high:
#         mid = (high + low) // 2
#         if arr[mid] < x:
#             low = mid + 1
#         elif arr[mid] > x:
#             high = mid - 1
#         else:
#             return mid
#     return -1

# numbers = [64, 34, 25, 12, 22, 11, 90]
# sorted_numbers = bubble_sort(numbers)                  # [11, 12, 22, 25, 34, 64, 90]
# print(binary_search(sorted_numbers, 22))  # 2



# def  palandrome(s):
#     s = s.replace(" ","").lower()
#     return s == s[::-1] 
# print(palandrome("A man a plan a canal Panama"))  # True


# def GCD(a,b):
#     lst = []
#     for i in range(1, a + 1):
        
#         if a % i == 0:
#             lst.append(i)
#     lst2 = []
#     for i in range(1, b + 1):
     
#       if b % i == 0:
#         lst2.append(i)
#     lst3 = [] 
#     for i in lst:
       
#         if i in lst2:
#             lst3.append(i)
#     return max(lst3)
# def LCM(a,b):
#     return (a * b) // GCD(a, b)

# print(LCM(12, 18))  # 36

# print(GCD(12, 18))  # 6    
    
# def char_frequency(s):
#     freq = {}
#     for i in s:
#         if i in freq:
#             freq[i] += 1
#         else:
#             freq[i] = 1
#     return freq

# print(char_frequency("hello"))  
            

# def add_task(tasks, task):
#     tasks.append(task)
# def view_tasks(tasks):
#     for i, task in enumerate(tasks, start=1):
#         print(f"{i}. {task}")




# tasks = []
# count = int(input("Enter the number of tasks: "))
# for i in range(count):
#     task = input(f"Enter task {i + 1}: ")
#     add_task(tasks, task)
# print("\nyour tasks are:")
# view_tasks(tasks)   
# def is_binary(n):
#  bunery_digit = []
#  while n > 0:  
#        if n % 2 == 0:
#            bunery_digit.append(0)
#        else:
#            bunery_digit.append(1)
#        n = n // 2
#  bunery_digit.reverse()
#  return bunery_digit

# print(is_binary(70))   



# import random

# numbers = random.randint(1, 50)
# gess_number = int(input("Guess a number between 1 and 50: "))

# while gess_number != numbers:
#     if gess_number < numbers:
#         print("Too low! Try again.")
#     else:
#         print("Too high! Try again.")
#     gess_number = int(input("Guess a number between 1 and 50: "))
 
# print("Congratulations! You guessed the number:", numbers)
    

# def same_elements(lst1, lst2):
#     return sorted(lst1) == sorted(lst2)
# print(same_elements([1, 2, 3], [3, 2, 1]))  


# def find_missing_number(lst): # show here that  lst coming on  that is lst = [2, 4, 3, 5, 6, 7, 8] ok
#   new_shord = sorted(lst)    # there thsi lst  shored  wriet and stor in  new_shord write 
#   n = len(lst) + 1  
#   missing_lst = []        # there teh fing totle number  how many present sho wthere they  fing 7 + 1 = 8 right 
#   for i in range(1, n + 1):  # there i is start 1 and theny going  n+1 tak and  n is 8 thate they fing 9 and when they  8 crosh an d find  9 then stop right 
#     if i not in lst:      # here  i = 1 is interd and  they check in lst 1 is  here or not if here there  they not interd and then second time loop  is  repert and if hanev the i return wriet 
#       missing_lst.append(i)
#   return missing_lst

# print(find_missing_number([2, 4, 3, 5, 6, 8]))   # 1
 

# def rotate_left(lst, k):
#    return lst[k:] + lst[:k]
# print(rotate_left([1,4,6,7], 2))
             
        


      
    


# def is_armstrong(n):
#     num = 0
#     digits = str(n)
#     power = len(digits)

#     for i in digits:
#          num += int(i) ** power
#     return num == n
# print(is_armstrong(432))


def count_case(s):
   upper = 0
   lower = 0
   for i in s:
      if i.isupper():
         upper += 1
      elif i.islower():
         lower += 1
   return upper, lower
print(count_case("hii How are you")) 




    



    
    
