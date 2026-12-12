info = {} #Empty Dictionary
print(type(info))

info = {1} #Set with single element
print(type(info))

days =set() #Empty Set
print(type(days))

days={"Monday", "Tuesday", "Wednesday", "Saturday", "Monday", "Thursday", "Friday", "Saturday", "Sunday"}
print(type(days))
print(days)   # Duplicates are automatically removed in set


nums = [1, 2, 3, 4, 5, 6.6, 7, 8, 9, 1.0, 1, 22, 3.76, 3, 5, 1,  4, 5.3, 6, 7, 8, 9, 10]
print(type(nums))
print(nums)

nums_set = list(set(nums)) #Convert list to set then list
print(type(nums_set))
print(nums_set)  # Duplicates are automatically removed in set


