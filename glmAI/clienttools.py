from pygame import mixer as playsound
import pygetwindow as gw
import keyboard as kt
import pyautogui as ptg
import pyperclip as ppc

import json,os,wave,pyaudio


#音频初始化
def souninit():
    playsound.init()


#播放音频
def playsoundct(path,vlum):

    pmusic = playsound.music
    pmusic.load(path)
    pmusic.set_volume(vlum)
    pmusic.play()


# 检查音频是否正在播放
def is_playing():
    return playsound.music.get_busy()


# 停止音频播放
def stop_sound():
    playsound.music.stop()
    soundunload()
def soundunload():
    playsound.music.unload()

#接收音频输入
def listensound(path,key):
    pa = pyaudio.PyAudio()

    stream = pa.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=16000,
                    input=True,
                    frames_per_buffer=2048)

    record_buf = []
    while kt.is_pressed(key):
        audio_data = stream.read(2048)      # 读出声卡缓冲区的音频数据
        record_buf.append(audio_data)

    with wave.open(path, 'w') as wf:          # 创建一个音频文件，名字为“01.wav"
        wf.setnchannels(1)                      # 设置声道数为2
        wf.setsampwidth(2)                      # 设置采样深度为
        wf.setframerate(16000)                  # 设置采样率为16000
        # 将数据写入创建的音频文件
        wf.writeframes("".encode().join(record_buf))






#ai可调用本地接口

def functionChice(functionname,dir):
    if functionname == "open_close_app":
        appControl(dir['appname'],dir['state'])
    elif functionname == "mouseHand":
        mouseHand(dir['mousepos'],dir['clickflag'],dir['button'])
    elif functionname == "inputText":
        inputText(dir['text'],dir['stream'])
    elif functionname == "keyHand":
        keyHand(dir['key'])



#启动/关闭应用程序的方法
def appControl(appname,state):


    try:
        with open('./appPath.json', 'r', encoding='utf-8') as file:
            jsondata = json.load(file)


        jsondata = jsondata[appname]
        apppath = jsondata["path"]
        title = jsondata["title"]
        



    except:
        print("\033[31m没有正确配置启动路径\033[0m")
        return
    
    else:
        if state:
            #启动应用
            os.system(apppath)
        timeout = 300
        time = 0
        while time < timeout:
            Windows = gw.getAllWindows()
            for window in Windows:
                if window.title == title:
                    windowKlbq = window
                    time = timeout
                    break
            time += 1

        try:
            if state:
                #设置为活动窗口
                windowKlbq.activate()
                pass
            else:
                #关闭窗口
                windowKlbq.close()

        except:
            print("\033[31m没有找到正在运行的窗口或者应用程序拒绝访问,timeout=300\033[0m")


#1920*1080，控制鼠标位置
def mouseHand(mousepos,clickflag,button):
    ptg.moveTo(mousepos)
    if clickflag:
        ptg.sleep(0.5)
        ptg.click(button=button)

#输入文本，采用pyperclip复制粘贴
def inputText(text,stream):
    if stream:
        ptg.write(text,0.2)
    else :
        ppc.copy(text)
        ptg.sleep(0.5)
        ptg.hotkey("ctrl","v")
        

#模拟键盘操作
def keyHand(key):
    ptg.press(key)



if __name__ == "__main__":
    pass
