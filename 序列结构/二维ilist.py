
#创建二维列表
lst=[
    ['城','环','同比'],
    ['北',102,120],
    ['上',130,120],
    ['西',103,120]
]
print(lst)

#遍历二维列表双层for循环
for row in lst: # 行
    for item in row: # 列
        print(item,end='\t')#加间隔
    print()#换行

#列表生成式  生成一个4行5列
lst1=[[j*i for j in range(5)]for i in range(4)]
print(lst1)


