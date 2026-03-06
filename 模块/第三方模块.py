#pip install 安装模块 /  pip uninstall 卸载模块 / python -m pip intall 升级版本
#在cmd中执行


#~# requests    爬虫处理HTTP请求第三方库
import requests
import re
#爬取天气预报
url='https://www.weather.com.cn/weather40d/101010100.shtml'# 爬虫打开的网站
resp=requests.get(url)
#设置编码格式
resp.encoding='utf-8'
print(resp.text) #resp响应对象， 对象名.属性名：resp.text  

#导入re，使用正则表达式提取指定数据
    #查找
    
city=re.findall('<span class="name">([\u4e00-\u9fa5]*)</span>',resp.text)
weather=re.findall('<span class="weather">([\u4e00-\u9fa5]*)</span>',resp.text)
wd=re.findall('<span class="wd">(.*)</span>',resp.text)#天气温度

print(city)
['景区', '三亚', '九寨沟', '大理', '张家界', '桂林', '青岛']
print(weather)
print(wd)


#打包输出 zip
lst=[]
for a,b,c in zip(city,weather,wd):
    lst.append([a,b,c])
for item in lst:
    print(item)
