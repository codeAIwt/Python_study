#字符串的验证

#  对数据的 合法 性验证

s0='hello'

#isdigit:只认识十进制
print(str.isdigit(s0))
print('123'.isdigit())
print('一二三'.isdigit())#False
print('0b00101'.isdigit())#False
print('ⅠⅡⅢⅣ'.isdigit())#False

print('-'*50)
#isisnumeric:
print('123'.isnumeric())
print('一二三'.isnumeric())#True
print('0b00101'.isnumeric())#False
print('ⅠⅡⅢⅣ'.isnumeric())#True
print('壹贰叁'.isnumeric())#True

print('-'*50)
#所有都是字母（包括中文）
print('hello你好'.isalpha())#True
print('hello你好一二三贰叁'.isalpha())#True
print('hello你好123'.isalpha())#False
print('ⅠⅡⅢⅣ'.isalpha())#False

print('-'*50)
#数字或字母
print('hello你好'.isalnum())#True
print('hello你好一二三贰叁'.isalnum())#True
print('hello你好123'.isalnum())#True
print('ⅠⅡⅢⅣ'.isalnum()) #True

#-------------------------------------------

print('-'*50)
#判断字符大小写
print(str.islower(s0))#s0='hello'#True
print('Hello'.isupper()) #False
print('你好hello'.islower())#True
print('你好HELLO'.isupper())#True

print('-'*50)
#首字母大写
print('Hello'.istitle())#True
print('Hello你好'.istitle())#True
print('HelloWorld'.istitle())#False
print('Hello World'.istitle())#True
print('Hello world'.istitle())#False

print('-'*50)
#判断是否是空白字符
print('\t'.isspace())#True
print(' '.isspace())#True
print('\n'.isspace())#True

#-----------------------------------

#字符串的拼接
s1='Hellow'
s2='world'
#(1)
print(s1+s2)

#(2)字符串.join()方法
print(''.join([s1,s2]))
    #使用空字符串进行   
print('*'.join([s1,s2,'kiana','mei']))#Hellow*world*kiana*mei   #字符串类型
print('爱'.join(['kiana','mei']))#kiana爱mei

#(3)直接拼接
print('hello''world')#helloworld

#(4)使用格式化字符串
print('%s%s'%(s1,s2))#元组
print(f'{s1}{s2}')
print('{0}{1}'.format(s1,s2))

#---------------------------------------

#字符串的去重操作
s='helloworldajdsdwiijssdddd'
#(1)字符串的not in
new_s=''
for item in s:
    if item not in new_s:
        new_s+=item
print(new_s)     #helowrdajsi

#(2)使用索引加Not in
new_s1=''
for i in range(len(s)):
    if s[i] not in new_s1:
        new_s1+=s[i]
print(new_s1)

#(3)通过集合去重+列表的排序     #利用集合元素不重复
new_s2=set(s)
lst=list(new_s2)
print(lst)
lst.sort(key=s.index)#排序
print(''.join(lst))
    
