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
files = [f for f in os.listdir(folder_path) if f.endswith('.json')][:10]

keywords = []
for filename in files:
    file_path = os.path.join(folder_path, filename)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f) #字典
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

for i, text in enumerate(keywords[:3]):
    print(f"第{i+1}条:\n{text}\n")
