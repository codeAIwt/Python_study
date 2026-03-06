import os
import json
import jieba.analyse

# 指定 JSON 文件所在目录
folder_path = r'数据可视化\ajaxResults'

# 用于存储处理后的 drama 内容
drama_texts = []

# 定义要去除的标点符号
punctuations = "，。！？；：“”‘’、《》【】（）()[]{}.,!?;:\"'"

# 获取目录中前 50 个 JSON 文件
files = [f for f in os.listdir(folder_path) if f.endswith('.json')][:50]

keywords = []

def keywordExtract(keywords):
    '''提取所有电影简介中的关键字，分析得到其权重'''
    for filename in files:
        file_path = os.path.join(folder_path, filename)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                drama = data.get("drama", "")
                # 去除标点
                for p in punctuations:
                    drama = drama.replace(p, "")
                drama_texts.append(drama)
                keywords += jieba.analyse.extract_tags(drama, withWeight=True)
        except Exception as e:
            print(f"处理文件 {filename} 时出错: {e}")

    # 打印前几条结果示例
    for i, text in enumerate(drama_texts[:3]):
        print(f"第{i+1}条:\n{text}\n")


def sumWeights(keywords):
    '''对关键字权重进行累加'''
    result = {}
    
    for key, value in keywords:
        #  如果关键词没有在字典中i则其权重直接为当前权重
        if  key not in result:
            result[key] = value
        #  如果关键词已经在字典中i则将其权重进行累加
        else:
            result[key] +=value

    #  倒序排列
    result = dict(sorted(result.items(), key=lambda result:result[1], reverse=True))#key=lambda：表示根据每个元素的第二个值进行排序
    print(result.items())
    return result

import  wordcloud

def drawWordCloud(result):
    '''绘制词云'''  
    #  中文字体路径，默认使用Windows下的仿宋字体
    font_path = r'C:\Windows\Fonts\simfang.ttf'

    #  设置字体路径，宽800高600，并且仅显示前50 个词
    ws = wordcloud.WordCloud(font_path=font_path,
                             width=800,
                             height=600,
                             max_words=50)

    #  根据提取关键词的结果构建词云
    ws.fit_words(result)

    #  将词云存入图片
    ws.to_file('cloud2.jpg')

def main():
    rs = []
    
    keywordExtract(keywords)
    rs = sumWeights(keywords)
    drawWordCloud(rs)

if __name__ == '__main__':
    main()
    
