import random
#字典是可变数据类型，元素无序
#键key不可以重复，值value可以
#键key相同时后一个会将前一个覆盖
#key：字符串，整数，浮点，元组可以


#字典的创建

#(1)
d13={1:'凯文',2:'爱莉',3:'阿波利亚',4:'伊甸',5:'维尔薇',6:'千劫',7:'苏',8:'樱',9:'科斯魔',10:'梅比乌斯',11:'格蕾修',12:'华',13:'帕朵'}

#(2)zip函数
lst1=[1,2,3,4,5,6,7]
lst2=['琪宝','芽衣','布洛妮娅','希儿','符华','小识','德丽莎','姬子老师']
圣芙蕾雅学园=zip(lst1,lst2)
print(圣芙蕾雅学园)#id
#print(list(圣芙蕾雅学园)) #以list形式输出[(1:'琪宝'),......,(8:姬子老师)]
d0=dict(圣芙蕾雅学园)
print(d0)#字典输出

#(3)使用参数
d=dict(cat=12,cat1=7)#cat是key
print(d)

t=(10,20)
print({t:10})#以tuple作键

#字典属于序列
print('max:',max(d))
print('min',min(d))
print('len:',len(d))

#删
#del d

#访问
print(d['cat'])#d[key],不存在时会报错
print(d.get('cat'))#d.get(key)，不存在时会指定默认值：None
print(d.get('java','不存在'))#指定默认值为：不存在

#遍历
for item in d.items():
    print(item)#key=value组成的一个元素(元组类型的元素)

for key,value in d.items():
    print(key,'>>',value)

#可变

#add
d['cat2']=13
print(d)

d1={11:'奥托',12:'瓦尔特',13:'凯文',14:'齐格飞'}
print(d1)
#获得所有的键
keys=d.keys()
print(keys)
print(list(keys))#列表输出
print(tuple(keys))#元组输出

#获得所有value
values=d.values()
print(values)
#同上

#以key——value形式，用list
lst=list(d.items())
print(lst)

d=dict(lst)
print(d)

#取出并删除
print(d.pop('cat'))
print(d)
print(d.pop(13,'不存在'))

#随机删除
print(d.popitem())
print(d)

#清空所有元素
d.clear()
print(d)
print(bool(d))#空字典，空列表，空元组的布尔值为false

#合并字典
di1={'a':10,'b':20}
di2={'c':30,'d':40}
merged_dicy=di1|di2
print(merged_dicy)

#生成式
#1
dr={item:random.randint(1,100) for item in range(4)}
print(dr)
#2
lst3=[11,12,13]
lst4=['琪猫猫','芽衣衣','布鸭鸭']
dr={key:value for key,value in zip(lst3,lst4)}
print(dr)