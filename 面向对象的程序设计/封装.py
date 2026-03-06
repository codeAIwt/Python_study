class Student():
    def __init__(self,name,age,gender):
        self._name=name     #  单下划线  self._name受保护的，只能本类和子类访问
        self.__age=age     #  双下划线  表示私有的，只能类本身去访问
        self.gender=gender    #普通实例属性，类的内部、外部、子类都能访问

    #属性的设置
    #使用@property 修饰方法，将方法转成属性使用(后加的)
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self,value):
        if value<0 or type(value)!=int:
            print('错误数据')
        else:
            self.__age=value

    def _fun1(self):    #受保护的
        print('子类及本身可以访问')
    def __fun2(self):    #私有的
        print('只有定义的类可以访问')
    def show(self): #普通方法
        self._fun1()    #类本身访问受保护的方法
        self.__fun2()   #类本身访问私有方法
        print(self._name)
        print(self.__age)

#创建一个学生类的方法
#类的外部
stu=Student('kiana',17,'女')    
print(stu._name)#kiana

#   加   @property
#    def age(self):
#        return self.__age
#前
#   print(stu.__age)//#AttributeError: 'Student' object has no attribute '__age'

#调用受保护的方法
stu._fun1()     #子类及本身可以访问
#私有方法
#   stu.__fun2()    #AttributeError: 'Student' object has no attribute '__fun2'

#访问私有实例
print(stu._Student__age)    #17         
stu._Student__fun2()    #只有定义的类可以访问
    #这两个方法不推荐使用

#------------------------------------------
#   加   @property
#    def age(self):
#        return self.__age
#后         
#只能查看值，无法修改
print(stu.age)    #17     

#尝试修改
#   stu.age=18  #AttributeError: property 'age' of 'Student' object has no setter
#   通过加 @property.setter
#加后
stu.age=18
print(stu.age)  #18

