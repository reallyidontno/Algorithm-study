a = [[1, 2], [3, 4]]
b = a
b[0] = [99, 100]
a[1].append(5)

print('a:', a)
print('b:', b)