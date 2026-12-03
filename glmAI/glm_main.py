import soundcs as sd
import clienttools as ct
import keyboard as kt

import os,json,content,requests







if __name__ == "__main__":

    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"




    #初始化音频路径
    soundpath = "./sound.wav"

    #初始化监听音频路径
    Listensoundpath = "./Listensound.wav"

    #设置音量为1
    vlum = 1

    #初始化音频播放
    ct.souninit()

    #是否开启语音
    voiceflag = False
    voicesound = False

    print("按space说话,shift+w键入文本,shift+esc开启/关闭语音,shift+s开启/关闭语音输入")

    while True:

        if kt.is_pressed("shift") and kt.is_pressed("w"):
            while kt.is_pressed("shift") and kt.is_pressed("w"):
                continue
            string = input("请输入（输入esc退出）:")

        elif kt.is_pressed("ctrl") and voicesound:
            print("\033[32m"+"开始说话"+"\033[0m")
            ct.listensound(Listensoundpath,"ctrl")
            try:
                string = sd.soundintotext(Listensoundpath)['text']
                print("\033[32m"+"你说:"+string+"\033[0m")
            except:
                print("\033[31m"+"语音识别失败(没有识别到文本)"+"\033[0m")
                continue


        elif kt.is_pressed("shift") and kt.is_pressed("esc"):
            voiceflag = not voiceflag
            print("\033[32m"+"语音"+("开启" if voiceflag else "关闭")+"\033[0m")
            while kt.is_pressed("shift") and kt.is_pressed("esc"):
                continue
            continue

        elif kt.is_pressed("shift") and kt.is_pressed("s"):
            voicesound = not voicesound
            print("\033[33m"+"语音输入"+("开启" if voicesound else "关闭")+"\033[0m")
            while kt.is_pressed("shift") and kt.is_pressed("s"):
                continue
            continue

        else:
            continue

        if string == "esc":
            break

        #停止播放
        if ct.is_playing():
            ct.stop_sound()
        else :
            ct.soundunload()



        # 获取回复
        response = requests.post(url, json=content.getReply(string)['payload'], headers=content.getReply(string)['headers'])
        responsejson = response.json()


        #获取文本回复
        try:
            soundtext = responsejson['choices'][0]['message']['content']

        except:
            print("\033[31m"+"服务端处理失败"+"\033[0m")
            print(responsejson)
            with open("./errorlog/server.json","w",encoding="utf-8") as f:
                json.dump(responsejson, f, ensure_ascii=False, indent=4)
            continue        

        #删除旧语音文件
        if os.path.exists(soundpath):
            os.remove(soundpath)

        #保存新语音文件
        if voiceflag:
            sd.postSound(soundtext,soundpath)

        #获取调用工具信息
        try:
            functioncalls = responsejson['choices'][0]['message']['tool_calls']
        except:
            functioncalls = None
        else:
            functionname = functioncalls[0]['function']['name']
            dir = json.loads(functioncalls[0]['function']['arguments'])
            ct.functionChice(functionname,dir)
                


        #获取完整回复信息
        content.getReplyjson(responsejson)
    


        #只获取文本回复结果
        print("jarvis:" + soundtext)


    
    
        #播放语音
        if os.path.exists(soundpath):
            ct.playsoundct(soundpath,vlum)





    print("结束会话")