#集合中只能存储不可变数据类型
#集合元素是无序的

#创建
s={10,20,13,30}
print(s)
#set()函数
s0=set()#空集合，bool=false
#当直接输出s={}时，此时是一个字典dict
s1=set('helloworld')
print(s1)

#s=set([10,13],[13,20]):Error,集合中不能存储列表
s2=set([10,11,12,13])
print(s2)

s3=set(range(1,10))
print(s3)

print('max',max(s3))
print('min',min(s3))
print('len',len(s3))
print('9在集合中',(9 in s3))

#集合的删除
del s2

#集合的操作符
A={1,2,13,14,15}
B={1,0,13,12,7}

#交集
print(A&B)
#并集
print(A|B)
#差集
print(A-B)
#补集，A和B的并集减去A和B的交集，即A和B中不同时存在的元素
print(A^B)
#添加元素
A.add(16)#没有则加
#删除
A.remove(15)#没有会报错
#清除所有元素
A.clear()
print(A)

#集合的遍历
for item in B:
    print(item)

#enumerate()，将一个可遍历的数据对象组合为一个索引序列，同时列出数据和数据下标
for index,item in enumerate(B):
    print(index,'-->',item)
    
#集合的生成式
s4={i for i in range(1,10) if i%2!=0}
print(s4)

