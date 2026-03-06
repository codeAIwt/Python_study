class Student:
    # 类属性：定义在类中，类方法外的变量
    school='圣芙蕾雅学园'
    
    #初始方法
    def __init__(self,names,age):#name,age是局部变量
        self.name=names  #左侧是实例属性，names是局部变量，将局部变量的值names赋值给实例属性
        self.age=age    #实例属性与局部变量可以相同
    #实例方法
    #定义在类中的函数，称为方法，自带一个参数self
    def show(self):
        print(f'wojaio:{self.name}，今年：{self.age}')
        
    #静态方法
    @staticmethod
    def sm():
        print('不能使用实例属性，也不能使用实例方法')
    
    #类方法
    @classmethod
    def cm(cls):#cls->class的缩写
        print('不能使用实例属性，也不能使用实例方法')

#####实例类都用对象调用，类类用类名调用

#  创建类的对象
stu=Student('kiana',17)   #self是自带参数，不用进行传参
#   实例属性用对象名打点调用
print(stu.name,stu.age)
#   类属性直接用类名打点调用
print(Student.school)

#实例方法，使用对象调用
stu.show()

#类方法，@classmathod修饰的
Student.cm()

#静态方法，用类名调用
Student.sm()

#----------------------------------------
print('-'*10)

#创建多个对象
stu1=Student('bronya',17)
stu2=Student('seele',17)
stu3=Student('kiana',17)
stu4=Student('mei',17)
stu5=Student('fuhua',50000)
print(type(stu))#<class '__main__.Student'>

Student.school='圣芙蕾雅学园'   #给类变量赋值

#   将学生对象存储到列表中
lst_stu=[stu1,stu2,stu3,stu4,stu5]  #列表中的元素是Student类型的对象
for item in lst_stu:    #item是lst_stu中的元素，是Student类型的对象
    item.show() # 对象名打点调用实例方法

#-------------------------------------------
print('-'*10)

#动态绑定属性和方法
print(stu1.name,stu1.age)
stu.gender='girl'
print(stu.name,stu.age,stu.gender)

def introduce():
    print('我是一个被动态绑定成stu对象的方法')
stu.fun=introduce    #动态绑定成stu对象的方法
#调用
stu.fun()   #我是一个被动态绑定成stu对象的方法

#------------------------------------------
print('-'*10)



