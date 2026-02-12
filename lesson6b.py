# importing lesson 6a into 6b


# method 1 
# import module-importing the entire module 

import lesson6a
lesson6a.add()


# method 2
# from module import what you want to import
# * means importing everything

from lesson6a import add,subtract

add()
subtract()