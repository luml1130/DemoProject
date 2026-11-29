def test01():
    for letter in 'Python':  # 第一个实例
        print("当前字母: %s" % letter)

    fruits = ['banana', 'apple', 'mango']
    for fruit in fruits:  # 第二个实例
        print('当前水果: %s' % fruit)

    print("Good bye!")
    #------------------通过序列索引迭代
    fruits = ['banana', 'apple', 'mango']
    for index in range(len(fruits)):
        print('当前水果 : %s' % fruits[index])

    print("Good bye!")

if __name__ == "__main__":
    test01()