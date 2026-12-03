
#此脚本用于生成跑步的json数据

import posStander as stander
import random as rd
import math
import json
import getjson as gj


def initrunPos():

    realRunPos = stander.runPos.copy() #初始化数据

    for i in range(len(stander.runPos)):


        #创建随机偏移
        th = rd.random()*3.14159*2
        r = rd.random()*stander.randR
        ds = (r*math.sin(th),r*math.cos(th))

        realRunPos[i] = (int(stander.runPos[i][0]+ds[0]),int(stander.runPos[i][1]+ds[1]))
    return realRunPos


def jsonmade():
    posdir = {
        "first": [],
        "second": [],
        "third": [],
        "fourth": [],
        "fifth": [],
        "sixth": []
    }

    for i in posdir.keys():
        posdir[i] = initrunPos()




    with open(stander.path,"w+") as f:
        json.dump(posdir,f)



    firstst = rd.randint(0,10) #随机选择第一个点作为起点
    firstPos = posdir['first'][firstst] 




    #重新初始化跑步坐标
    for i in posdir.keys():
        for j in range(len(stander.runPos)):
            ruP = gj.getRunPos(i)
            puti = (j+firstst)%len(posdir[i])
            posdir[i][j] = ruP[puti]
    
    posdir['firstpos'] = firstPos



    with open(stander.realpath,"w+") as f:
        json.dump(posdir,f)

