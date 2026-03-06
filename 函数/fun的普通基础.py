#def 函数名（参数）
#   函数体
#   [return返回值列表]  #不必须

def get_sum(n):
    s=0
    for i in range(1,n+1):
        s+=i
    print(f'1到{n}之间的累加为:{s}')

get_sum(10)#调用函数

#------------------------------------
print('-'*10)
#参数传递
# 1位置参数
def happy_birth(name,age):
    print('祝'+name+'生日快乐')
    print(str(age)+'岁生日快乐')
    #调用时参数个数与位置先后一致
happy_birth('kiana',17)
    #-------------------
# 关键字参数
happy_birth(age=17,name='seele')    
  #与定义处的参数名一致
happy_birth('mei',age=17)
#happy_birth(name='kiana',17)   #Error"位置参数不能出现在关键字参数之后"
    #--------------------
#默认值参数      需要在位置参数之后，否则会报错def happy_birth1(name='kiana',age):
def happy_birth1(name='kiana',age=17):
    print('祝'+name+'生日快乐')
    print(str(age)+'岁生日快乐')   
    #   name='kiana',age=17
#此时可以只传一个或不传    #"位置参数不能出现在关键字参数之后"
#位置传：
happy_birth1('mei') #happy_birth1(18)   是Error，18传给了name
#关键字传：
happy_birth1(age=18)
    
    #-------------------
#个数可变的位置参数，参数前加一颗星
def fun1(*para):
    print(type(para))   #元组 
    for item in para:
        print(item)
fun1(10,20,30,40)
fun1(10)
fun1([11,22,33],[11,12,13]) #item_max=1,有两个元素，一个列表为一个元素

    #-------------------
#个数可变的关键字参数，加两颗星
def fun2(**kwpara):
    print(type(kwpara)) #字典
    for key,value in kwpara.items():
        print((key,'->',value))
fun2(name='Elysia',age=17,heigh=163,weight=54.8)    #关键字传参

d={'name':'Elysia','age':17,'heigh':163,'weight':54.8}#字典
##  fun2(d)  TypeError:不可以这样传
fun2(**d)    #可以这样  用两颗星进行系列解包操作

#----------------------------------------
#return返回值   多个时为元组类型
print('-'*10)
def calc(a,b):
    print(a+b)

calc(10,20) #30
print(calc(1,2))    #None

def calc1(a,b):
    s=a+b
    return s #将s返回给函数调用处去处理

get_s=calc1(1,2)
print(get_s)    #3
get_s2=calc1(calc1(1,2),3)
print(get_s2)   #  6（1+2+3）

    #---------------------------
print('-'*10)
def get_sum(num):
    sum=0
    odd=0   #奇数和
    even=0  #偶数和
    for i in range(1,num):
        if i%2==0:
            even+=i
        else:
            odd+=i
        sum+=i
    return odd,even,sum #三个值

result=get_sum(10)
print(type(result)) #<class 'tuple'>元组
print(result)   #(25, 20, 45)

#解包赋值

a,b,c=get_sum(10)
print(a,b,c)    #25 20 45

