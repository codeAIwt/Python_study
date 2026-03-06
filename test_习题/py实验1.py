dicts = {0:'zero',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine'}
def converter():

    try:
        num = input("请输入需要转化的数字：")
        num = list(num)
        
        for i in range(len(num)):
            item = int(num[i])
            print(dicts[item],end='-' if i < len(num)-1 else '')
            
    except ValueError:
        print("\n请输入数字")
    except EOFError:
        print("\n输入被意外终止")
    except Exception as e:
        print("\n发生未知错误")
converter()
