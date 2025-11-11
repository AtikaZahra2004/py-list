f=['a','b','c']
f[1]='k'  #mutable
f.append('o') #appemd
f.insert(2,'g')  #insert
f.extend(['p','w','d'])  #extend
f.remove('a')
f.pop(1)
del f[0]
f.clear()
print(f)

matrix = [[1, 2], [3, 4]]
print(matrix[0][0])  
# a=[1,2,3]*2
# print(a)
a = (1, 2, 3)
b = a
b += (4, 5)
print(a)
print(b)