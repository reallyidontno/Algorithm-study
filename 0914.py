"""
a = [1,2,3]
b = a
b.append(5)
print('a: ', a)
print('b: ', b)
"""

"""
a = [[1,2],[3,4]]
b = a[:]
b.append(5)
print('a: ', a)
print('b: ', b)
"""

"""
a = [1,2,3]
b = a[:]
b.append(5)
print('a: ', a)
print('b: ', b)
"""

"""
a = [[1, 2], [3, 4]]
b = a[:]
a[1].append(5)
print('a: ', a)
print('b: ', b)
"""

import copy
a= [[1, 2], [3, 4]]
b= copy.deepcopy(a)
a[1].append(5)
print('a: ', a)
print('b: ', b)