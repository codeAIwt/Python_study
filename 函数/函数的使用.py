##局部变量的作用域

def calc(a,b):
    s=a+b
    return s
    ##a,b,s都是局部变量
    

##全局变量的作用域

a=100#全局变量
    
    #当全局变量和局部变量同时存在时，局部变量的优先级更高

def calc1(b,c):
    s=a+b+c
    return s

def calc2(a,b):
    global s    #使用了global使s变成了全局变量
    s=300   #申明和赋值必须分开执行
print(calc2(10,20))
print(s)    #使用了global使s变成了全局变量

#-----------------------------------------
print('-'*10)

#匿名函数的使用
#1
s1=lambda a,b:a+b   #s1表示一个匿名函数
print(type(s1)) #<class 'function'>函数
print(s1(10,20))

#2
lst=[11,12,13,14]
for i in range(len(lst)):
    print(lst[i])
print()
    #列表取值
for i in range(len(lst)):
    result=lambda x:x[i] #根据索引取值 
    #<class 'function'>函数
    print(result(lst))

    #-------------------------
stu_scores=[
    {'name':'kiana','score':61},
    {'name':'mei','score':95},
    {'name':'bronya','score':98},
    {'name':'fuhua','score':100}
]
stu_scores.sort(key=lambda x:x.get('score'),reverse=False) #降序
print(stu_scores)

#-----------------------------------------
print('-'*10)
#递归函数
   #效率低
    #n！
def fac(n):
    if n==1:
        return 1
    else:
        return n*fac(n-1)
print(fac(5))

    #斐波那契
def fac1(n):
    if n==1 or n==2:
        return 1
    else:
        return fac1(n-1)+fac1(n-2)
print(fac1(9))

for i in range(1,10):
    print(fac1(i),end='\t')#不换行输出
print()#换行

#-------------------------------------------
#常用内置函数
  #类型转换
    ##bool/str/int/float()
    ##list/tuple/set/dict(sequence*序列)  tuple:元组  set:集合  dict:字典

    #list:[12,13,14] ->str:[12,13,14]

    #'3.14'不能转为int,能转为float，没有''可以；'a'不可以转int、float。
  ##-------------------------- ==================
 
  #数学函数
print(abs(-25))#绝对值
print(divmod(13,4))#商和余数    (3, 1)

print(max('hello')) #Ascll码    o
print(min([10,4,13,24,12,7]))   #4

print(sum([10,13,12,7]))#求和
print(pow(10,2))#x(10)的y(2)次幂

print(round(3.1415926))   #四舍五入,保留整数
print(round(3.6415926))  
print(round(3.1415926,2))  #两位小数
print(round(3141.5926,-1))  # -1：四舍五入个位  3140.0

   ##---------------------------==================

  #常用迭代器操作函数
lst0=[1,2,3,5,4,13,21]

    #排序 ---------------------
print(sorted(lst0)) #[1, 2, 3, 4, 5, 13, 21]
print(sorted(lst0,reverse=True))#[21, 13, 5, 4, 3, 2, 1]

    #反向----------------------
ne_lst=reversed(lst0)
print(type(ne_lst)) #<class 'list_reverseiterator'>迭代器对象
print(list(ne_lst)) #[21, 13, 4, 5, 3, 2, 1]

    #zip-----------------------
lst1=['a','b','c','d']
lst2=[1,3,5,12,7]
zipobj=zip(lst1,lst2)
print(type(zipobj)) #<class 'zip'>
#print(list(zipobj)) #$[('a', 1), ('b', 3), ('c', 5), ('d', 12)] tuple为元素的list

    #enumerate  还用于遍历，见于list，tuple---------------------
enum=enumerate(lst2,start=1)
print(type(enum))   #<class 'enumerate'>
    #print(list(enum))   #[(1, 1), (2, 3), (3, 5), (4, 12), (5, 7)]
print(tuple(enum))  #((1, 1), (2, 3), (3, 5), (4, 12), (5, 7))

    # all----------------------
lst3=['',1,2,3]
print(all(lst3))#False
print(all(lst2))#True

    # any-----------------------
print(any(lst3))#True

    # next  在迭代器(不是list或tuple)中获取元素--------------------
    #print(list(zipobj)) #$[('a', 1), ('b', 3), ('c', 5), ('d', 12)] 
print(next(zipobj)) #('a', 1)
print(next(zipobj)) #('b', 3)
print(next(zipobj)) #('c', 5)

    # filter ------------------------
        #返回对象为迭代器
def fun(num):
    return num%2==1
obj=filter(fun,range(10))   #   将range（10）中0-9的数字全都执行一次fun函数
                            #   并进行判断，将结果为true的放到obj中存储
print(list(obj))    #[1, 3, 5, 7, 9]

    # map--------------------------
    #返回对象为迭代器
def upper(x):
    return x.upper()    
new_lst=['hello','world','python']
obj2=map(upper,new_lst)
print(list(obj2))   #['HELLO', 'WORLD', 'PYTHON']

   ##---------------------------==================
#1,format++++++
print(format(3.14,'20'))    #                3.14//数值默认左对齐
print(format('kiana','20')) #kiana               //字符串默认右对齐
print(format('kiana','*<20'))#kiana***************//<：左对齐
print(format('mei','*>20')) #*****************mei

print(format(3.14159,'.2f'))#3.14
print(format(20,'b'))   #二进制
print(format(20,'o'))   #八进制
print(format(20,'x'))   #十六进制
print(format(20,'X'))   #十六进制

#2，len+++++++++

#3，id++++++++++->内存地址

#4，type++++++++

#5，eval++++++++->去掉字符串左右的引号参与计算
