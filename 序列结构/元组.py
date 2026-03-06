#元组是不可变序列
#即不可实现 增 删 改 操作
#元组的操作类似list
#tuple较list快，可以作为字典的键(而list不可以)


t=('hello',[10,11,13],'python',13)
print(t)

#内置函数tuple()创建元组
t1=tuple('helloworld')
print(t1)
t2=tuple([10,20,30,13])
print(t2)


#判断元素是否在元组中
print('10在元组中:',(10 in t))
print('10不在元组中:',(10 not in t))

#特值
print('最大值:',max(t2))
print('min:',min(t2))
print('len:',len(t))
print('查序列:',t2.index(10))
print('次数：',t.count(10))

#若元组中只有一个元素，逗号不能省，否则数据类型不是元组
y=(10,)
print(y,type(y))

#删元组
del t2

#遍历与list一致
#也可以使用enumerate()函数

#访问>>索引
print(t[0])
t3=t1[0:3:2]#元组的切片操作，类似list

#元组生成式>>与list不同>>方式类似，结果不同
t0=(i for i in range(1,4))#结果是一个生成器对象
print(t0) #id
t0=tuple(t0)#转为元组
print(t0)

#遍历
#for item in t0:
#   print(item)
#print(t0.__next__()) 取出第1个元素

    #需要将
    #t0=tuple(t0)#转为元组
    #print(t0)
    #注释掉

#print(t0.__next__()) 取出2
#print(t0.__next__()) 取出3；取完后t0=tuple(t0) print(t0)>>得到()



