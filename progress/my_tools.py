def reverse(string):
    return string[::-1]


def  count_even(lst):
    count = 0
    for i in lst:
        if i % 2 == 0:
            count += 1
    return count


def palindrome(s):
    backwards = s[::-1]
    return backwards == s


