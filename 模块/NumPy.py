import numpy as np

# Create a NumPy array from a list of numbers
numbers = [1, 2, 3]
array1 = np.array(numbers)
array2 = np.array([1, 2, 3])
array3 = np.array([[1, 2, 3], [4, 5, 6]])
array_bool = np.array([True, False, True])

print(type(array1)) # <class 'numpy.ndarray'>
print(array1.shape) # (3,)shape返回数组的形状，返回一个元组，元组的长度为数组的维度，元组的每个元素表示对应维度的大小, 此为一维数组，三个元素，形状为(3,)
print(array3.shape) # (2, 3) 此为二维数组，两个维度，第一个维度大小为2，第二个维度大小为3，形状为(2, 3)

#基本运算：
print(array1 + 1)  # [2 3 4]
print(array1 + array2)  # [2 4 6]
print(array1 + array3)  # [[2 4 6] [5 7 9]]

print(array1 * array2)  # [1 4 9]
print(array1 * array3)  #

print(array1 / array2)  # [1.         0.66666667 0.5       ]
print(array1 ** array2)  # [1 4 27]
print(array1 % array2)  # [0 0 0]
#相同位置的元素进行运算，返回一个新的数组，原数组不变

#切片：
print(array1[1:3])  # [2 3]
print(array3[1:3, 1:3])  # [[5 6] [8 9]]
print(array1[1:3] + array1[1:3])  # [4 6]
array1[1:3] = 10  # [1 10 10]
l = [1, 2, 3, 4, 5]
l[1:3] = [10, 10]  # [1, 10, 10, 4, 5]
l[1:3] = [10, 10, 10]  # [1, 10, 10, 10, 4, 5]
#l[1:3] = 10  # TypeError: can only assign an iterable

#-----------------------------------------------------------

#变换np中元素的数据类型和type函数(dtype)：
arr1 = np.array([1, 2, 3])
print(arr1.dtype)  # int64
float_arr1 = arr1.astype(np.float64) #astype()方法可以将数组中的元素转换为指定的数据类型，返回一个新的数组，原数组不变
print(float_arr1.dtype)  # float64

#np的range函数：
arr2 = np.arange(10)  # [0 1 2 3 4 5 6 7 8 9]
arr3 = np.arange(1, 10, 2)  # [1 3 5 7 9]

#copy函数(可以切片拷贝)：
arr4 = arr3.copy()  # [1 3 5 7 9] # 深拷贝，复制一个新的数组，修改一个数组，另一个数组不会改变
arr3[0] = 100  # [100 3 5 7 9]
print(arr4)  # [1 3 5 7 9]
arr5 = arr3  # [100 3 5 7 9] # 浅拷贝，指向同一个内存地址，修改一个数组，另一个数组也会改变

#转置：
arr6 = np.arange(12).reshape(3, 4)  # [[0 1 2 3] [4 5 6 7] [8 9 10 11]]
print(arr6.T)  # [[0 4 8] [1 5 9] [2 6 10] [3 7 11]]

#BOOL索引：
name = np.array(['Bob', 'Jack', 'Rose','Bob','Bob'])
data = np.random.randn(5, 4)  # 随机生成一个5*4的矩阵
print(data)
data = data.T
print(data)
print(data[:,name == 'Bob'])

#花式索引：
arr = np.empty((8, 4))  # 创建一个空数组，8行4列，元素为随机值
for i in range(8):  # 循环8次，每次生成一个随机数，赋值给数组的第i行
    arr[i] = i  # 第i行赋值为i
print(arr[[2,0,1]])# 花式索引，返回一个新的数组，原数组不变，[2,0,1]表示第2行，第0行，第1行，返回一个新的数组，原数组不变
arr_new = arr[[0,2],[1,3]]  # 花式索引，返回一个新的数组，原数组不变，[0,2]表示第0行，第2行，[1,3]表示第1列，第3列，返回一个新的数组，原数组不变
print(arr_new)  # [[1. 3.] [6. 7.]]

