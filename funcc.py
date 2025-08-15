# # functions

# # def greet(name):
# #     f"Greetings: {name}!"

# # greet(name="Saim") # value of param is calld as arg

# # def is_even(n):
# #     if n%2 == 0:
# #         return True
# #     else:
# #         return False

# # print(is_even(4))

# # nums = []

# # for i in range(11):
# #     user_inpt = int(input("Give a number to append: "))
# #     nums.append(user_inpt)

# # print(nums)

# def seq(x):
#     return x*x

# y = int(input("input any num"))
# seq(y)

# def area(leng, wid):
#     return leng*wid


def print_in_range(start, end, mode='even'):
    nums = []
    if mode == 'even':
        for i in range(start, end, 2):
            nums.append(i)
    elif mode == 'odd':
        for i in range(start + 1, end, 2):
            nums.append(i)
    elif mode == 'both':
        for i in range(start, end):
            nums.append(i)
    else:
        return "Un Supported mode!"
    return nums


print(print_in_range(0, 10, mode='even'), end='')
print(print_in_range(0, 10, mode='odd'))