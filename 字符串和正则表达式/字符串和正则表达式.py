#字符串的常用操作
s1='Helloworld'
low_s1=s1.lower()#全小写化

upp_s1=s1.upper()#全大写化
print(s1,low_s1,upp_s1)

#分割
e_mail='www@httpew.com'
lst_email=e_mail.split('@')#得到一个列表
print(lst_email[0],lst_email[1],len(lst_email))

#统计字符串出现的次数
print(e_mail.count('o'))

#字符串的检索(首次出现的位置【序列】)
print(s1.find('o'))
print(s1.find('q'))#没有时返回(输出)-1

print(s1.index('o'))
# print(s1.index('q'))   #ValueError,没有会报错

#判断前缀和后缀

print(s1.startswith('Hell'))#True
print(s1.startswith('H'))#True
print(s1.startswith('h'))#False
    #判断是以某子串开头的

print('demo.py'.endswith('.py'))#True
print('text.txt'.endswith('.txt'))#True
    #可用.endswith()方法判断字符串的后缀名

#字符串的替换
re_s1=s1.replace('o','琪亚娜',1)#用后一个替换前一个，1：是替换次数(默认全部替换)  #Hell琪亚娜world
print(re_s1)

#字符串在指定范围的居中
print(s1.center(20))   
#     Helloworld      
print(s1.center(20,'*'))#*****Helloworld*****

#去掉字符串左右的空格

s='   hello   world   '
print(s.strip())#都去，结果是新字符串对象
print(s.lstrip())#只去掉左侧
print(s.rstrip())#只去掉右侧


#去掉指定的字符串

s2=s1
print(s2.strip('ld'))#Hellowor
#默认取出所有的'ld'
print(s2.lstrip('ld'))#Helloworld
print(s2.rstrip('ld'))#Hellowor

#格式化字符串，用于连接不同类型的字符串，否则会报错

#1 占位符
    #%s：字符串格式
    #%d：十进制
    #%f：浮点
Name='kiana'
age=17
score=60.0
print('name:%s,age:%d,score:%1f'%(Name,age,score))

#2 f-string
print(f'姓名：{Name},年龄：{age},成绩：{score}')

#3 使用format方法
print('姓名：{0}，年龄：{2},成绩{1}'.format(Name,score,age))
print('姓名：{0}，年龄：{1},成绩{2}'.format(Name,age,score))


#格式化字符串的详细格式
s='helloworld'
print('{0:*<20}'.format(s))#字符串显示宽度为20，左对齐，空白办法用*
#<:左；>：右；^:居中
#居中2
print(s.center(20,'*'))

#千分位分隔符（只适用于整数与浮点数）
print('{0:,}'.format(987654321.32147))#987,654,321.32147


#精度
print('{0:.2f}'.format(3.1415926))

#字符串类型，表示最大显示长度
print('{0:.5}'.format('helloworld'))

# 整数类型
a=425
print('二进制:{0:b},十进制:{0:d},八进制:{0:o},十六进制:{0:x},十六进制:{0:X}'.format(a))
#二进制:110101001,十进制:425,八进制:651,十六进制:1a9,十六进制:1A9

#浮点数类型
b=3.1415926
print('{0:.2f},{0:.2E},{0:.2e},{0:.2%}'.format(b))
#3.14, 3.14E+00, 3.14e+00, 314.16%


#字符串的编码和解码
#str>>>>byte
s='琪亚娜'
scode=s.encode(errors='replace')#默认utf-8，中文占3个字符
print(scode)

scode_gbk=s.encode('gbk',errors='replace')# gbk中中文占两字节
print(scode_gbk)#errors='replace：出错时用 ？替换

s1='耶♪'
scode1=s1.encode('gbk',errors='ignore')#errors='ignore':出错时忽略
print(scode1)
scode2=s1.encode('gbk',errors='replace')#errors='replace':出错时用 ？替换
print(scode2)#b'\xd2\xae?'
#scode2=s1.encode('gbk',errors='strict')#出错时报错##UnicodeEncodeError: 'gbk' codec can't encode character '\u266a' in 
#print(scode2)

#解码
print(bytes.decode(scode_gbk,'gbk'))
####      scode_gbk=s.encode('gbk',errors='replace')# gbk中中文占两字节
print(bytes.decode(scode,'utf-8'))

