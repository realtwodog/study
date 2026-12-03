import json

with open("./stander.json","r") as f:
    posdir = json.load(f)

standerpos = posdir["standerpos"] #以食堂坐标为定标原点
randR = posdir["randR"] #随机半径

#跑图坐标38个采样点
runPos = posdir["runPos"] #跑图坐标38个采样点

buttonPos = posdir["button"] #按钮坐标
centerPos = posdir["center"] #中心坐标

textPos = posdir["textpos"] #文本框坐标

path = "./runPos.json" #跑图坐标json文件路径
realpath = "./realRunPos.json" #实际跑图坐标json文件路径



#pos1作为中心坐标计算到pos2的鼠标坐标
def gotoMath(pos1,pos2):
    v = (pos2[0]-pos1[0],pos2[1]-pos1[1])
    return (centerPos[0]+v[0],centerPos[1]+v[1])



