import random

#创建list
lst=['hello','world',98,12.3]
lst1=list('helloworld')#'h','e','l','l','o','w','o','r','l','d'
lst2=list(range(1,10,2))#1,3,5,7,9,步长为2
lst0=list([1,2,3,4,5,6,7,8,9])
print(lst0[-1:-5:-1])#[9, 8, 7, 6],步长为-1
#运算
print(min(lst1))
print(len(lst))
print(max(lst1))
print(lst2*3)#重复3次
print(lst+lst1+lst2)
#查找
print(lst1.count('o'))#统计'o'
print(lst1.index('o'))#'o'第一次出现的位置
#删除list
lst3=[1,2,3]
del lst3#删除列表的引用
#列表的遍历
    #1.enumerate函数的使用(枚举)
for index,item in enumerate(lst,start=1):
    print(index,item)
        #index:序号(不是索引）start=1,说明是从1开始；item:元素
    #2.for循环
for item in lst:
    print(item)

    #3.索引
for i in range(0,len(lst)):
    print(lst[i])

#list的增
lst.append(1)#在最后增加一个元素
lst.insert(2,'list')#在索引为2增加元素，其他后移
lst.extend([1,'hello'])#将字符串中的字符逐个添加到列表中的，索引为2的后面

#list的删
lst.remove('world')#不会返回值
print(lst.pop(1))#在列表中取出并删除索引为1的元素
lst.clear()#清除所有元素

#list的逆向输出
lst1.reverse()#会改变lst1的顺序，不会产生新的list

#list的拷贝（产生新列表(地址id不同)）
new_lst=lst1.copy()

#list的排序
lst1.sort(key=str.lower,reverse=False)#False:升序(默认) key：方法(none默认)
    #根据ASCII排（先大写后小写（升序））,key=str.lower:忽略大小写
asc_lst=sorted(lst2)#默认与sort一致，产生新的list

#list的生成式
lst4=[item*item for item in range(10)]#循环10次，每次元素是item的平方；1,4,9......
print(lst4)
lst5=[random.randint(1,100) for _ in range(10)]#生成10个1到100的随机数
print(lst5)
lst6=[i for i in range(10) if i%2==0]
print(lst6)
    

    