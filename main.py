# 1-misol
lst = [1, 2, 3, 4, 5]
new_lst = list(map(lambda x: x ** 2, lst))
print(new_lst)

# 2-misol
a = [1, 2, 3]
b = [4, 5, 6]
result = list(map(lambda x, y: x + y, a, b))
print(result)

# 3-misol
strings = ["salom", "hello", "python"]
upper_strings = list(map(lambda s: s.upper(), strings))
print(upper_strings)

# 4-misol
nums = [1, 2, 3, 4, 5, 6]
odd_nums = list(filter(lambda x: x % 2 == 1, nums))
print(odd_nums)

# 5-misol
words = ["hi", "python", "dunyo", "salom", "kitob"]
result = list(filter(lambda s: len(s) > 5, words))
print(result)
