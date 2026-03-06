
#try-except
try:
    num1=eval(input('被除数为：'))
    num2=eval(input('除数为：'))
    
    result=num1/num2
    print('result=',result)
    
except ZeroDivisionError:
    print('Error!除数为0')
    
except ValueError:
    print('Error!字符串无法转为数字')
    
except BaseException:
    print('未知异常')    
    
#---------------------------------------    
    
#try-except-else    
    
try:
    num1=eval(input('被除数为：'))
    num2=eval(input('除数为：'))
    
    result=num1/num2

    
except ZeroDivisionError:
    print('Error!除数为0')
    
except ValueError:
    print('Error!字符串无法转为数字')
    
else:
    print('result=',result)

#--------------------------------------

#try-except-else-finally

try:
    num1=eval(input('被除数为：'))
    num2=eval(input('除数为：'))
    
    result=num1/num2

    
except ZeroDivisionError:
    print('Error!除数为0')
    
except ValueError:
    print('Error!字符串无法转为数字')
    
else:
    print('result=',result)

finally:#无论except还是else都必定执行
    print('执行完毕')

#-------------------------------------

#raise  提醒程序抛出异常
try:
    gender=input('请输入你的性别:')
    if gender!='男'and gender!='女':
        raise Exception('性别只有男女')
    else:
        print('收到指令')
except Exception as e:  # e 是Exception的别名
    print(e)    #性别只有男女

#主动引发异常
# raise Exception(ZeroDivisionError)





                                                                                 