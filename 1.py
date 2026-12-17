print("NYC?")
def get_min_max(numbers):
    return min(numbers), max(numbers)   # returns a tuple

result = get_min_max([4, 1, 9, 2])
print(result)        
low, high = result    
print(low, high)     

t = (1, 2, 3, 4)
print(t[1])        
print(t[1:3])       
print(len(t))       
print(t.count(2))   
for x in t:
   print(x)

