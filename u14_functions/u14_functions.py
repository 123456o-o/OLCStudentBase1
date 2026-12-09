# # # functions -> group codes tgt into 1 block 



# #function with no parameters
# def hello():
#     print("how are you")


# # #call the function to use it
# # hello()


# #say hello to someone w a name
# # have parameter

# def greeting(yourname, myname):
#     print(f"Hello {yourname}")

#     hello()

#     print(f"My name is {myname}")

# greeting("jim", "tom")
# #code order, 23, 17, 18, 20, 6, 7, 24, (...), 25, (.....)




#area of square
def area_square(length):

    area = length * length

    return area




totalarea = 0

nums = [23,54,36,756,623,43,75,659,645,47,87]

for  i in nums:
    totalarea = area_square(i) + totalarea

print(totalarea)





