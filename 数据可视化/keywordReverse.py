result  =  {}

for key, value in keywords:
    #  如果关键词没有在字典中i则其权重直接为当前权重
    if  key not in result:
        result[key] = value
    #  如果关键词已经在字典中i则将其权重进行累加
    else:
        result[key] +=value

#  倒序排列
result = dict(sorted(result.items(), key=lambda result:result[1], reverse=True))
