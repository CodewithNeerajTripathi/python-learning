# def even_odd(n):
#     if n%2==0:
#         return True
#     else:
#         return False

# number = even_odd(int(input("Enter a number: ")))
# print(number)


# def even_odd(n):
#     result = n % 2 == 0
#     return result
# number = even_odd(int(input("Enter a number: ")))
# print(number)


# def reverse(string):
#     return string[::-1]

# words = reverse(input("Enter a string: "))
# print(words)
   
# def palindrome(s):
#     reverse = s[::-1]
#     return reverse == s

# name = palindrome(input("Enter a string: "))
# print(name)


# def fctorial(n):
#     count = 1
#     for i in range(1, n+1):
#         count = count * i
#     return count

# number = fctorial(int(input("Enter the number")))
# print(number)


# def vowels(string):
#     count = 0
#     for i in string:
       
#         if i in "aeiou":
#             count += 1
#     return count
# name = vowels(input("Enter name"))
# print(name)


# def prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True

# number = prime(int(input("Enter a number: ")))
# print(number)


# def second_largest(numbers):
#    sorted_list = sorted(set(numbers))
#    if len(sorted_list) < 2:
#        return None
#    return sorted_list[-2]

   

 

# print(second_largest([1, 2, 3, 4, 5]))


# def remove_duplicates(lst):
#     results = []
#     for item in lst:
#         if item not in results:
#             results.append(item)
#     return results

# print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))


# def count_words(string):
#     count = len(string.split())
#     return count
# phrase = count_words(input("Enter a string: "))
# print(phrase)
    
# def anagram(str1, str2):
#     return sorted(str1) == sorted(str2) 

# sting1 = anagram("listen", "silent")   # True
# string2 = anagram("hello", "world")  

# print(sting1)

# def sum_list(lst):
#     count = 0

#     for i in lst:
#         count += i
    
#     return count / len(lst)
# list_number = sum_list([1, 2, 3, 4])
# print(list_number)

# def count_even(lst):
#     count = 0
#     for i in lst:
#         if i % 2 == 0:
#             count += 1
#     return count

    
# print(count_even([1, 2, 3, 4, 5, 6]))


# def fint_number(lst , n):
#     if n not in lst:
#         return False
#     else:
#         return True
# number = fint_number([1, 2, 3], int(input("enter the number")))
# print(number)


# def fint_number(lst , n):
#     new_lst = []
#     for i in lst:
#          if i > n:
#             new_lst.append(i)
#     return new_lst
# number = fint_number([1, 2, 3,7,8,9], int(input("enter the number")))
# print(number)

# def celsius_to_fahrenheit(c):
#     f = c*9/5 + 32
#     return f    

# celsius = celsius_to_fahrenheit(int(input("Enter the celsius: ")))
# print(celsius)



# def specell_corrector(string, s):
#     count = 0
#     for i in string:
#         if s == i:
#             count += 1

#     return count

# print(specell_corrector("banana", "a"))

# def sum_digits(n):
#    total = 0 
#    while n > 0:
#       last_digit = n % 10
#       total += last_digit
#       n = n // 10
#    return total



# print(sum_digits(190234))


# def leap_year(year):
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         return True
#     else:
#         return False
# years = leap_year(2024)
# print(years)

# def  is_alldigits(string):
#     for i in string:
#         if not i.isdigit():
#             return False
#     return True 
# print(is_alldigits("12345"))
# print(is_alldigits("123a45"))