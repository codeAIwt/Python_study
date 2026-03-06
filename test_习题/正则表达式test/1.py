s='abcdefg,abcd,hijklmn'
world=input('请输入要查次数的字母：')
print('{0}在{1}中一共出现了{2}次'.format(world,s,s.upper().count(world.upper())))

#------------------------------------

lst=[
    ['01','电风扇','美的',500],
    ['02','洗衣机','TCL',1000],
    ['03','微波炉','老板',400],
]
print('编号\t\t名称\t\t品牌\t\t单价')

for item in lst:    #item是每一行的索引，元素为每一行的list
    for i in item:
        print(i,end='\t\t')
    print()#换行

for item in lst:
    item[0]='0000'+item[0]  #item[0]:是item这一list的索引为0的元素：'01'
    item[3]='${0:.2f}'.format(item[3])
print()#换行
print()#换行

print('编号\t\t名称\t\t品牌\t\t单价')
for item in lst:    #item是每一行的索引，元素为每一行的list
    for i in item:
        print(i,end='\t\t')
    print()#换行

#--------------------------------------------



