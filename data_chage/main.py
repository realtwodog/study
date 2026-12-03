

if __name__ == '__main__':

    import matplotlib.pyplot as plt


    # 使用read()一次性读取整个文件
    with open('cs.txt', 'r') as f:
        content = f.read()

    #初始化变量
    Data = []
    Time = []
    str = ''

    for i in range(len(content)):

        #遍历幅值
        if content[i] == 'D' and content[i+1] == 's':
            i = i+2
            while True:
                str = str + content[i]
                i = i+1
                if content[i] == 'D' and content[i+1] == 'e':
                    break
            Data.append(float(str))
            str = ''

        #遍历时间
        elif content[i] == 'T' and content[i+1] == 's':
            i = i+2
            while True:
                str = str + content[i]
                i = i+1
                if content[i] == 'T' and content[i+1] == 'e':
                    break
            Time.append(int(str))
            str = ''
    plt.plot(Time, Data)
    plt.show()