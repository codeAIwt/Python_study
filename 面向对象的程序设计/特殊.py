
#~#特殊方法
# + :__add__()  a.__add__(b)或a+b
# - :__sub__()
# <,<=,== :__lt__(),__le__(),__eq__()
# >,>=,!= :__gt__(),__ge__(),__ne__()
# *,/ :__mul__(),__truediv__()
# %,// :__mod__(),__floordiv__()
# ** :__pow__()
#上述两种方式都可以


#~#特殊属性
#obj.__dict__  对象的属性字典   实例属性
#obj.__class__  对象所属的类    及对象是那个类的
#class.__bases__   类的父类元组    例如(<class 'object'>)
#class.__base__   类的父类    例如 <class 'object'>，如果继承了N个，只显示第一个
#class.__mro__  类的层次结构    例如C继承了A,B: (<class '__main__.C'>,<class '__main__.A'><class '__main__.B'>,<class 'object'>)
#class.__subclasses__   类的子类列表  有子类时显示子类，无显示空列表:[]


#~#赋值与拷贝
# 赋值：同一个对象，只是形成新变量
# 浅拷贝：对象的子对象不拷贝，引用同一子对象
# 深拷贝：copy模块，递归拷贝对象及子对象，及源对象和拷贝得的对象所有子对象都不相同
class CPU():
    pass
class Disk(): #硬盘
    pass
class Computer():
    def __init__(self,cpu,disk):
        self.cpu=cpu
        self.disk=disk

cpu=CPU()   #创建对象
disk=Disk()

compt=Computer(cpu,disk)
#赋值
compt1=compt
print(compt,'子对象地址:',compt.cpu,compt.disk)#与compt1一致
print(compt1,compt1.cpu,compt1.disk)#<__main__.Computer object at 0x000001FAA3933E90>
                    # <__main__.CPU object at 0x000002B6914A4E30> <__main__.Disk object at 0x000002B691653DD0>
#---------------------------------------
#浅拷贝
import copy
com=copy.copy(compt)    #com是新产生的
print(com,com.cpu,com.disk)#<__main__.Computer object at 0x0000029A10BCC1D0> 
        #此处与compt一致：<__main__.CPU object at 0x000002B6914A4E30> <__main__.Disk object at 0x000002B691653DD0>
#--------------------------------------
#深拷贝
com1=copy.deepcopy(compt)   
print(com1,com1.cpu,com1.disk)  #与compt都不一致：<__main__.Computer object at 0x000001F208E7C0E0>
        #<__main__.CPU object at 0x000001F208E7CAD0> <__main__.Disk object at 0x000001F208E7CA40>