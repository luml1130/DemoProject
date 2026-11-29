# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

#1、同一行显示多条语句：
import sys; x = 'runoob'; sys.stdout.write(x + '\n')

#2、print 默认输出是换行的，如果要实现不换行需要在变量末尾	加上逗号 ,。
x="a"
y="b"
# 换行输出
print(x)
print(y)
# 不换行输出
print(x, y)