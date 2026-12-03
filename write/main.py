import pyautogui as pag
import keyboard


def writestring(string,time):
    words = ""

    for i in range(len(string)):
        if string[i] != '<':
            words = words + string[i]
        elif string[i] == '<':
            pag.write(words, interval=time)
            pag.sleep(time)
            pag.press('enter')
            pag.sleep(time)
            words = ""

    pag.write(words, interval=time)


if __name__ == "__main__":
    print("作为主程序运行")
    while True:
        string = input("复制内容(输入exit退出,在要换行的地方输入<):")
        if string == "exit":
            break

        print("按下ctrl开始运行")
        keyboard.wait('ctrl')

        # 使用 end 参数实现单行打印
        for i in range(3):
            print(f"\r\033[1;33m{3-i}\033[0m",end= " ")
            pag.sleep(1)
        print(f"\r\033[1;33m0\033[0m")
        print("\033[1;34m程序正在运行\033[0m")
        writestring(string,0.02)
        print("\033[1;32m程序运行结束\033[0m")

