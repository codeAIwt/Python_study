#pandas建立在numpy基础上，是一个开源的数据分析库，提供了高性能、易用的数据结构和数据分析工具。
#pandas是一个强大的数据分析工具，它提供了高效的数据处理和分析能力，能够处理各种类型的数据，包括数值型、文本型、时间序列等

import pandas as pd #导入pandas库，使用别名pd，数据加载到DataFrame中，DataFrame是pandas库中的一个数据结构，类似于Excel中的表格

#dF_csv = pd.read_csv('C:\\Users\\Administrator\\Desktop\\1.csv') #读取csv文件，使用read_csv()方法，参数为文件路径，返回DataFrame对象
#print(dF_csv) #输出DataFrame对象，显示数据
#dF_xlsx = pd.read_excel('C:\\Users\\Administrator\\Desktop\\1.xlsx') #读取excel文件，使用read_excel()方法，参数为文件路径，返回DataFrame对象


data = {'state':['Ohio','Ohio','Ohio','Nevada','Nevada'],
      'year':[2000,2001,2002,2001,2002],
      'pop':[1.5,1.7,3.6,2.4,2.9]}
dF = pd.DataFrame(data,index=['1','2','3','4','5']) #创建DataFrame对象，使用DataFrame()方法，参数为字典，返回DataFrame对象,index为行索引
print(dF)


dF1 = dF.reindex(index=['5','4','3','2','1'],columns=['year','state','pop']) #重新索引，使用reindex()方法，参数为列索引，返回DataFrame对象,columns为列索引,index为行索引
print(dF1)#重新索引后，数据会按照新的索引顺序排列，缺失的值会用NaN填充


#删除行和列
dF2 = dF1.drop('5') #删除行，使用drop()方法，参数为行索引，返回DataFrame对象,drop()方法默认删除行，axis=0为行，axis=1为列
print(dF2)#删除行后，数据会按照新的索引顺序排列，缺失的值会用NaN填充

dF3 = dF1.drop('pop',axis=1) #删除列，使用drop()方法，参数为列索引，返回DataFrame对象,axis=1为列
print(dF3)
print(dF)#不会修改原DataFrame对象


#pandas实验：

da1 = pd.read_table(r'D:\WorkSpace\work_develop\Python\ml-1m\movies.dat', sep='::', names=['MovieID', 'Title', 'Genres'], encoding='ISO-8859-1')
da2 = pd.read_table(r'D:\WorkSpace\work_develop\Python\ml-1m\ratings.dat', sep='::', names=['UserID', 'MovieID', 'Rating', 'Timestamp'])
da3 = pd.read_table(r'D:\WorkSpace\work_develop\Python\ml-1m\users.dat', sep='::', names=['UserID', 'Gender', 'Age', 'Occupation', 'Zip-code']) 

# (1) 合并数据，使用merge()方法，参数为两个DataFrame对象，on为合并的列，返回DataFrame对象,merge()方法默认按照列名合并，how='inner'为内连接，how='outer'为外连接，how='left'为左连接，how='right'为右连接
new_da0 = pd.merge(da1,da2,on='MovieID') 
_da = pd.merge(new_da0,da3,on='UserID') 
print(_da)
#先合并da1和da2，再合并da3，得到新的DataFrame对象new_da

# (2) 产生另一个DataFrame
pivod_da = _da.pivot_table(index='Title',columns='Gender',values='Rating',fill_value=0) #透视表，使用pivot_table()方法，参数为行索引，列索引，值，返回DataFrame对象,fill_value=0为缺失值填充为0
print(pivod_da)

# (3) 过滤数据不够500条的电影：
new_da_count = _da.groupby('MovieID').size()
filter_rating = _da[_da['MovieID'].isin(new_da_count[new_da_count >= 500].index)]
print(filter_rating)

# (4) M最不喜欢的电影：
man_rating = _da[_da['Gender'] == 'M']
sort_man_rating = man_rating.sort_values(by='Rating',ascending=True)
print(sort_man_rating.head())

# (5) 使用两种方法得到分歧最大男性观众更喜欢的电影

# 方法一：计算每部电影的评分标准差
movie_std = man_rating.groupby('MovieID')['Rating'].std()
sorted_std = movie_std.sort_values(ascending=False)
print(sorted_std.head())

# 方法二：计算每部电影的评分极差
movie_range = man_rating.groupby('MovieID')['Rating'].apply(lambda x: x.max() - x.min())
sorted_range = movie_range.sort_values(ascending=False)
print(sorted_range.head())

# (6) 通过计算得分数据的方差（var），找出分歧最大的电影（不考虑性别因素）
movie_var = da2.groupby('MovieID')['Rating'].var()
sorted_var = movie_var.sort_values(ascending=False)
print(sorted_var.head())

