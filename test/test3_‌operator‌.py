def suanTest():
    a = 21;b = 10;c = 0
    c = a + b,print ("1 - c 的值为：", c) #1 - c 的值为： 0
    c = a - b,print ("2 - c 的值为：", c) #2 - c 的值为： (31, None)
    c = a * b,print ("3 - c 的值为：", c) #3 - c 的值为： (11, None)
    c = a / b,print ("4 - c 的值为：", c) #4 - c 的值为： (210, None)???
    c = a % b,print ("5 - c 的值为：", c) #5 - c 的值为： (2.1, None)

    # 修改变量 a 、b 、c
    a = 2;b = 3;c = a**b,print ("6 - c 的值为：", c) #6 - c 的值为： (1, None)
    a = 10;b = 5;c = a//b,print ("7 - c 的值为：", c) #7 - c 的值为： (8, None)

def bijiaoTest2():
    a = 21;b = 10;c = 0
    c = a > b,print ("1 - c 的值为：", c) #1 - c 的值为： (True, None)
    c = a < b,print ("2 - c 的值为：", c) #2 - c 的值为： (False, None)
    c = a == b,print ("3 - c 的值为：", c) #3 - c 的值为： (False, None)
    c = a != b,print ("4 - c 的值为：", c) #4 - c 的值为： (True, None)
    c = a >= b,print ("5 - c 的值为：", c) #5 - c 的值为： (True, None)
    c = a <= b,print ("6 - c 的值为：", c) #6 - c 的值为： (False, None)

def bijiaoTest3():
    a = 21
    b = 10
    if a == b:
        print("1 - a 等于 b")
    else:
        print("1 - a 不等于 b")
    if a != b:
        print("2 - a 不等于 b")
    else:
        print("2 - a 等于 b")

if __name__ == "__main__":
    #suanTest()
   # bijiaoTest2()
    bijiaoTest3()

#a = 21;b = 10;print(a / b) # 2.1