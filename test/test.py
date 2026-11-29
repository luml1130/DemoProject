def main():
    """程序的主逻辑入口"""
    print("Hello, World!")
    # 在这里放置你的核心业务逻辑
def main2():
    counter = 100 # 赋值整型变量
    miles = 1000.0 # 浮点型
    name = "John" # 字符串
    print(counter) # python2 语法 print counter
    print(miles)
    print(name)

def main3():
    #多个变量赋值
    a = b = c = 1
    #您也可以为多个对象指定多个变量。例如：
    a, b, c = 1, 2, "john"

    list = [ 'runoob', 786 , 2.23, 'john', 70.2 ]
    tinylist = [123, 'john']
    print(list)          # 输出完整列表
    print(list[0])       # 输出列表的第一个元素
    print(list[1:3])     # 输出第二个至第三个的元素
    print(tinylist * 2)  # 输出列表两次 [123, 'john', 123, 'john']
    print(list + tinylist)  # 打印组合的列表

def StringTest():
    str = 'Hello World!'
    print(str)          # 输出完整字符串
    print(str[0])       # 输出字符串中的第一个字符
    print(str[2:5])     # 输出字符串中第三个至第五个之间的字符串
    print(str[2:])      # 输出从第三个字符开始的字符串
    print(str * 2)      # 输出字符串两次 Hello World!Hello World!
    print(str + "TEST") # 输出连接的字符串

#元组是另一个数据类型，类似于 List（列表）
#元组用 () 标识。内部元素用逗号隔开。但是元组不能二次赋值，相当于只读列表。
def tupleTest():
    tuple = ('runoob', 786 , 2.23, 'john', 70.2 )
    tinytuple = (123, 'john')
    print(tuple)          # 输出完整元组
    print(tuple[0])       # 输出元组的第一个元素
    print(tuple[1:3])     # 输出第二个至第三个的元素
    print(tinytuple * 2)  # 输出元组两次
    print(tuple + tinytuple) # 打印组合的元组
    #以下对元组的操作是无效的，因为元组不允许更新，而列表是允许更新的：
    ''' 
    tuple = ('runoob', 786, 2.23, 'john', 70.2)
    list = ['runoob', 786, 2.23, 'john', 70.2]
    tuple[2] = 1000  # 元组中是非法应用
    list[2] = 1000  # 列表中是合法应用
    '''
'''
字典(dictionary)是除列表以外python之中最灵活的内置数据结构类型。列表是有序的对象集合，字典是无序的对象集合。
两者之间的区别在于：字典当中的元素是通过键来存取的，而不是通过偏移存取。
字典用"{ }"标识。字典由索引(key)和它对应的值value组成。
'''
def dictTest():
    dict = {}
    dict['one'] = "This is one"
    dict[2]     = "This is two"
    tinydict = {'name': 'john','code':6734, 'dept': 'sales'}
    print(dict['one'])       # 输出键为 'one' 的值
    print(dict[2])           # 输出键为 2 的值
    print(tinydict)          # 输出完整的字典
    print(tinydict.keys())   # 输出所有键
    print(tinydict.values()) # 输出所有值

# 只有当该文件被直接运行时，才执行 main()
if __name__ == "__main__":
    #main3()
    #StringTest()
    #tupleTest()
    dictTest()