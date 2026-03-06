class Person:#  默认继承了object
    def __init__(self,name,age):
        self.name=name
        self.age=age 
    def show(self):
        print(f'大家好，我是：{self.name},{self.age}岁')
        
    def __str__(self) -> str:
        return '这是重写__str__方法后print(per)的结果'    
        
#Student类继承Person类
class Student(Person):
    def __init__(self, name, age,stuno):
        super().__init__(name, age) #表示调用父类的初始化方法
        self.stuno=stuno
    def show(self):     #方法重载（写）
        super().show()
        print(f'学号为:{self.stuno}')
        
class Doctor(Person):
    #先写初始化方法
    def __init__(self, name, age,department):
        super().__init__(name, age)
        self.department=department
    def show(self):
        
        print(f'我叫{self.name},{self.age}岁，我是一个：{self.department}')
        
        
stu=Student('kevin',24,1013)
doc=Doctor('su',24,'主治医生')
stu.show()
doc.show()#子类没有时才调用父类的
#------------------------------------------------
print('-'*10)
    #多继承
class father1():
    def __init__(self,name):
        self.name=name
    def show1(self):
        print('1dff')
        
class father2():
    def __init__(self,age) -> None:
        self.age=age
        
    def show2(self):
        print('2dff')
        
class Girl(father1,father2):
    def __init__(self, name,age,gender):
        father1.__init__(self,name)
        father2.__init__(self,age)
        self.gender=gender
        
girl=Girl('kiana',17,'女')
girl.show1()
girl.show2()

#--------------------------------------------------
print('-'*10)
#方法重写
#鉴于上方Person父类的两个子类：Student和Doctor


#--------------------------------------------------
#多态
class Person1():
    def eat(self):
        print('五谷杂粮')
    
class Cat():
    def eat(self):
        print('fish')
        
class Dog():
    def eat(self):
        print('骨头')
        
#三个类中都有一个eat方法
#python 中直接写的，函数
def fun(obj):#obj为形式参数，未知类型
    obj.eat()# 通过obj(对象)调用eat方法
    
#创建三个类的对象
per1=Person1()
cat=Cat()
dog=Dog()

#调用fun函数
fun(per1)#python中的多态，不关心对象的数据类型，只关心对象是否有同名方法
print(type(per1))#<class '__main__.Person1'>,此时obj的类型也是Person1
fun(cat)
fun(dog)

#---------------------------------------------------
#object类，为写明继承对象时，默认继承得有object类
per=Person('kiana',17)#创建对象时默认自动调用__new__(创建对象), 
                   #__init__(初始化对象属性值)方法
print(dir(per)) #查看具有的属性和方法

print(per)#<__main__.Person object at 0x000001E2FA0CC980>
          # __str__(默认输出对象地址)方法
          #这是重写__str__方法后print(per)的结果
