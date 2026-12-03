import json
import posStander as stander


#获取第一次初始化不包含路径信息的跑图坐标
def getRunPos(posid):

    with open(stander.path,"r") as f:
        posdir = json.load(f)
    
    return posdir[posid]

#获取实际跑图坐标
def getRealRunPos(posid):
    with open(stander.realpath,"r") as f:
        posdir = json.load(f)
        
    return posdir[posid]



