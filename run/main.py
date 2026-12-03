import pyautogui as pygui
import posStander as stander
import getjson as gj
import keyboard as kb
import runInit as ri

pygui.PAUSE = 0.4


stopE = True #是否停止跑步
exitE = False #是否退出程序



#点击按钮操作
def clickButton():
    pygui.moveTo(stander.buttonPos)
    pygui.click(duration=0.1)

#重新定标

def reSet():
    pygui.moveTo(stander.textPos)
    pygui.click(duration=0.1)
    pygui.press("enter")

def kbSet(event):
    global stopE,exitE
    if event.name == "esc":
        exitE = True
    elif event.name == "space":
        stopE = not stopE
    




if __name__ == "__main__":


    while True:
        str = input("请输入enter生成跑步路线:")
        if str == 'enter':
            ri.jsonmade()
            break

    firstPos = gj.getRealRunPos("first")
    secondPos = gj.getRealRunPos("second")
    thirdPos = gj.getRealRunPos("third")
    fourthPos = gj.getRealRunPos("fourth")
    fifthPos = gj.getRealRunPos("fifth")
    sixthPos = gj.getRealRunPos("sixth")


    runDir = {
        "first": firstPos,
        "second": secondPos,
        "third": thirdPos,
        "fourth": fourthPos,
        "fifth": fifthPos,
        "sixth": sixthPos
    }


    del firstPos
    del secondPos
    del thirdPos
    del fourthPos
    del fifthPos
    del sixthPos

    
    firstPos = gj.getRealRunPos("firstpos")

    print("程序初始化完成,请按shift键开始到起点,按space键开始跑步,按esc键退出程序,运行过程中可按space键暂停跑步")

    kb.wait('shift')
    pygui.moveTo(stander.gotoMath(stander.standerpos,firstPos)) #移动到起点坐标
    pygui.click(duration=0.1)
    
    clickButton()

    kb.on_press(kbSet)
    kb.wait('space')   

    print("开始跑步")

    runf = ['first','second','third','fourth','fifth','sixth']
   
    for i in range(len(runf)):
        if exitE:
            break
        for j in range(len(stander.runPos)-1):
            pygui.sleep(0.5)
            if exitE:
                break
            if stopE:
                kb.wait('space')
            
            pygui.moveTo(stander.gotoMath(runDir[runf[i]][j],runDir[runf[i]][j+1])) #移动到跑图坐标

            pygui.click(duration=0.1)
            clickButton()

        if i != len(runf)-1:
            reSet() 
            pygui.sleep(1)
            pygui.moveTo(stander.gotoMath(stander.standerpos,runDir[runf[i+1]][0])) #移动到跑图坐标
            pygui.sleep(1)
            pygui.click(duration=0.1)
            clickButton()
    
    print("跑完了")
    

            
 