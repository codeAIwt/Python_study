date=eval(input('请输入要匹配的数据'))

match date:
    case {'name':'kiana','birthday':'12月7号'}:
        print('dict')
    case [11,12,13]:
        print('list')
    case (10,20,30):
        print('tuple')
    case _:#相当于多重if中的else
        print('null')

fruits=['apple','orange','pear','grape']
counts=[1,3,5,7]
#集合是无序的
for f,c in zip(fruits,counts):
    match f,c:
        case 'grape',7:
            print('7串葡萄')
        case 'pear',5:
            print('5个梨子')
        case 'orange',3:
            print('3个橘子')
        case 'apple',1:
            print('1个苹果')
        case _:
            print('else')
            
        