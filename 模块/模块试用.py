
#  1.    #random

import random

random.seed(10)
    #设计随机数的种子，种子相同时，每次的执行结果也相同
print(random.random()) # [0.0,0.1)左闭右开
print(random.random())

random.seed(10)
print(random.randint(1,100)) #包含边界:[1,100]

for i in range(5):
    print(random.randrange(1,10,3))
    #产生5个在[1,10)，步长为3的数（1,4,7）
    
print(random.uniform(1,100)) #[1,100]的随机小数

lst=[i for i in range(1,11)]
print(random.choice(lst))#lst是列表，称为序列
print(lst)
random.shuffle(lst) #随机排序
print(lst)

##--------------------------------------------------------------
print('-'*10)

#    2.   #time

import time

now=time.time()
print(now)  #1728729917.2528574   当前时间戳

obj=time.localtime()    #获得当前时间 struct_time对象
print(obj)#tm_year=2024, tm_mon=10, tm_mday=13, tm_hour=17, tm_min=44, tm_sec=37, tm_wday=6, tm_yday=287, tm_isdst=0)

obj1=time.localtime(60)
print(obj1)#tm_year=1970, tm_mon=1, tm_mday=1, tm_hour=8, tm_min=1, tm_sec=0, tm_wday=3, tm_yday=1, tm_isdst=0)
print(type(obj1))#<class 'time.struct_time'>
print(obj1.tm_year)#年
print(obj1.tm_mon)#月
print(obj1.tm_mday)#日
print(obj1.tm_hour)#时
print(obj1.tm_min)#分
print(obj1.tm_sec)#秒
print(obj1.tm_wday)#[0,6]，0表示星期一
print(obj1.tm_yday)#今天是今年的第几天
print(time.ctime())#时间戳对应字符串：Sun Oct 13 17:51:06 2024

#日期时间格式化，转字符串   strftime
print(time.strftime('%Y-%m-%d',time.localtime()))
    #2024-10-13
print(time.strftime('%H:%M:%S',time.localtime()))
    #17:54:06
print(time.strftime('%B',time.localtime()))#October     #月份名称
print('%A星期的名称:',time.localtime())#%A星期的名称: time.struct_time(tm_year=2024, tm_mon=10, tm_mday=13, tm_hour=17, tm_min=56, tm_sec=36, tm_wday=6, tm_yday=287, tm_isdst=0)

#字符串转<class 'time.struct_time'>     strptime
print(time.strptime('1999-12-07','%Y-%m-%d'))
#time.struct_time(tm_year=1999, tm_mon=12, tm_mday=7, tm_hour=0, tm_min=0, tm_sec=0, tm_wday=1, tm_yday=341, tm_isdst=-1)

time.sleep(1)#程序暂停1秒，然后继续运行

print('hello')

##------------------------------------------------------------
print('-'*10)


#   3.  datatime  #较time常用 ，包含了time和data
from datetime import datetime   #在datatime模块中导入datatime类

nowTime=datetime.now()
print(nowTime)

#手动创建datatime对象
dt1=datetime(2000,12,7,12,0,0)
print('dt1的数据类型:',type(dt1),'dt1的日期为:',dt1)
print('年:',dt1.year,'月:',dt1.month,'日:',dt1.day)
print('时:',dt1.hour,'分:',dt1.minute,'秒:',dt1.second)

begin_day=datetime(2016,10,14,12,0,0)
end_day=datetime(2023,3,3,12,0,0)
print('2016年10月14日比2023年3月3日早吗',begin_day<end_day) # True


# datetime转字符串
nowdt=datetime.now()
nowdt_str=nowdt.strftime('%Y/%m/%d %H:%M:%S')
print(type(nowdt),nowdt)#<class 'datetime.datetime'> 2024-10-13 18:43:45.372921
print(type(nowdt_str),nowdt_str)#<class 'str'> 2024/10/13 18:43:45

str_dt='2016年9月28日 12:00:00'
dt_dt=datetime.strptime(str_dt,'%Y年%m月%d日 %H:%M:%S')
print(dt_dt,type(dt_dt))#2016-09-28 12:00:00 <class 'datetime.datetime'>

# timedelta
#需要from datetime import datetime 然后才
from datetime import timedelta
dt2=datetime(2000,12,7)-datetime(2000,4,13)
print(type(dt2),'相差：',dt2)# <class 'datetime.timedelta'> 相差：238 days, 0:00:00

# 创建timedelta对象
td=timedelta(10)# 创建timedelta 10 天 的对象
print(td)   #10 days, 0:00:00
td1=timedelta(13,3600)# 13天3600秒
print(td1)#13 days, 1:00:00
td2=timedelta(13,12,7,8)# 13天12时7分8秒 Error
print(td2) #13 days, 0:00:12.008007 不能这样创建
