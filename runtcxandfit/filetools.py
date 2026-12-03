import os
import xml.etree.ElementTree as etree
from xml.dom import minidom as md
import config



def xmlTotcx(filename):
    filepath = config.mainpath+"/"+filename
    try:
        filen,ext = os.path.splitext(filepath)
        if ext == ".xml":
            os.rename(filepath,filen+".tcx")
        elif ext == ".tcx":
            os.rename(filepath,filen+".xml")
    except:
        print("文件不存在")



#生成运动数据节点
def trackpoint(time,pos,apaceet,speed,watts):
    #创建Trackpoint根节点
    root = etree.Element("Trackpoint")
    #创建时间节点
    timeet = etree.Element("Time")
    timeet.text = time

    #创建坐标节点
    posroot = etree.Element("Position")
    posLa = etree.Element("LatitudeDegrees")
    posLo = etree.Element("LongitudeDegrees")
    posLa.text = pos[1]
    posLo.text = pos[0]
    posroot.append(posLa)
    posroot.append(posLo)


    #创建拓展节点
    exetion = etree.Element("Extensions")
    value = etree.Element("ns3:TPX")
    speede = etree.Element("ns3:Speed")
    speede.text = speed
    value.append(speede)
    pace = etree.Element("ns3:RunCadence")
    pace.text = apaceet
    value.append(pace)
    wattse = etree.Element("ns3:Watts")
    wattse.text = watts
    value.append(wattse)
    exetion.append(value)

    #生成完整节点
    root.append(timeet)
    root.append(posroot)
    root.append(exetion)



    return root


#生成tcx主题结构
def tcxroot(namespace,starttime,totaltime,meter,maxspeed,calorie,sportkind,avp,avcd,mdcd,avw,mw):
    #创建根节点
    root = etree.Element("TrainingCenterDatabase",namespace)
    #创建活动节点
    activity = etree.Element("Activities")
    root.append(activity)
    #创建运动节点
    sport = etree.Element("Activity",{"Sport":sportkind})
    activity.append(sport)
    #创建开始时间节点
    starttimeet = etree.Element("Id")
    starttimeet.text = starttime
    sport.append(starttimeet)
    #创建开始节点
    startet = etree.Element("Lap",{"StartTime":starttime})
    sport.append(startet)
    #创建总时间节点
    totaltimeet = etree.Element("TotalTimeSeconds")
    totaltimeet.text = totaltime
    startet.append(totaltimeet)
    #创建距离节点
    meteret = etree.Element("DistanceMeters")
    meteret.text = meter
    startet.append(meteret)
    #创建速度节点
    speedet = etree.Element("MaximumSpeed")
    speedet.text = maxspeed
    startet.append(speedet)
    #创建卡路里节点
    calorieet = etree.Element("Calories")
    calorieet.text = calorie
    startet.append(calorieet)
    ins = etree.Element("Intensity")
    ins.text = "Active"
    startet.append(ins)
    triggermethod = etree.Element("TriggerMethod")
    triggermethod.text = "Manual"
    startet.append(triggermethod)
    #创建轨道节点
    tracket = etree.Element("Track")
    startet.append(tracket)
    
    #创建扩展节点
    exetion = etree.Element("Extensions")
    ns = etree.Element("ns3:LX")
    avspeedet = etree.Element("ns3:AvgSpeed")
    avspeedet.text = avp
    ns.append(avspeedet)
    avcadenceet = etree.Element("ns3:AvgRunCadence")
    avcadenceet.text = avcd
    ns.append(avcadenceet)
    maxcadenceet = etree.Element("ns3:MaxRunCadence")
    maxcadenceet.text = mdcd
    ns.append(maxcadenceet)
    avwatts = etree.Element("ns3:AvgWatts")
    avwatts.text = avw
    ns.append(avwatts)
    maxwatts = etree.Element("ns3:MaxWatts")
    maxwatts.text = mw
    ns.append(maxwatts)
    exetion.append(ns)
    startet.append(exetion)




    return root





def formatxml(root):
    rootstr = md.parseString(etree.tostring(root, encoding='utf-8'))
    formatRoot = rootstr.toprettyxml(indent="    ", encoding='utf-8')
    return formatRoot




#创建文件
def createfile(filepath,xmlstr):
    try:
        with open(filepath, "wb") as f:
            f.write(xmlstr)
    except:
        print("文件不存在")

if __name__ == '__main__':

   
    d = trackpoint("2023-08-01T10:00:00Z",("40","116"),"10","1.0","100")
    
    d1 = trackpoint("2023-08-01T10:00:01Z",("40.000001","116.000001"),"10","1.0","100")
   
    k = tcxroot(config.namespace,"2023-08-01T10:00:00Z","3600","1000","1.0","100","10","1.0","100","100","100","100")
    try:
        k.find("Activities").find("Activity").find("Lap").find("Track").append(d)
        k.find("Activities").find("Activity").find("Lap").find("Track").append(d1)
        xmlstr = formatxml(k)
    except:
        print("节点不存在")

    createfile(config.mainpath+"/cs.tcx",xmlstr)
