                            
#search：在整个字符串中搜索 % 第一个 % 匹配的值，若匹配成功则结果为Match对象否则为None
#findall：用于在整个字符串中搜索所有符合正则表达式的值，结果为一个列表类型
#sub：实现对字符串中指定子串的替换
#split：分隔字符串

import re

pattern='\d\.\d+'
#   +:限定符    \d:0-9数字出现一次或多次
s1='python 1.3'
match1=re.match(pattern,s1,re.I)# re.I:Ignore/忽略大小写
print(match1)    #none  
s2='1.3 python'
match2=re.match(pattern,s2,re.I)
print(match2)   #<re.Match object; span=(0, 3), match='1.3'>

print('match2匹配的起始位置:',match2.start())
print('match2匹配的结束位置:',match2.end())
print('匹配区间的位置元素:',match2.span())
print('待匹配的字符串:',match2.string)
print('匹配的数据:',match2.group())

#------------------------------------------------------ 
 
s3='python 1.3 i study 2.1' 
s4='1.3python i study day'
match3=re.search(pattern,s3)
match4=re.search(pattern,s4)
print(match3) # <re.Match object; span=(7, 10), match='1.3'>
print(match4) # <re.Match object; span=(0, 3), match='1.3'> #没有时：none

print(match3.group())
print(match4.group())

#------------------------------------------------------

lst=re.findall(pattern,s3)
lst1=re.findall(pattern,s4)
print(lst)  #['1.3', '2.1']
print(lst1) 

#-----------------------------------------------------

pattern1='黑客|破解|反爬'
s='我学习Python,想破解VIP视频,Python可以实现无底线反爬吗?'
new_s=re.sub(pattern1,'xxx',s)
print(new_s)        #我学习Python,想xxxVIP视频,Python可以实现无底线xxx吗?

s5='https://www.baidu.com/s?wd=kiana&rsv_spt=1'
pattern2='[?|&]'
lst2=re.split(pattern2,s5)
print(lst2)         #['https://www.baidu.com/s', 'wd=kiana', 'rsv_spt=1']



