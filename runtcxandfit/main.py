import filetools as ft
import config
import jwmath as jm
import track_math as tm
import random
import tcx_to_fit as tcx



def intTstr(pos):
    return (str(round(pos[0],6)),str(round(pos[1],6)))


def runStander(namespace,starttime,track,sporkind,dist,filename):


    starttime = jm.clock(starttime,-3600*8)
    #创建tcx数据框架
    root = ft.tcxroot(namespace=namespace,starttime=starttime,totaltime="text",meter="text",maxspeed="text"
                      ,calorie="text",sportkind=sporkind,avp="text",avcd="text",mdcd="text",avw="text",mw="text")
    
    #创建实际运动轨迹
    realtrac = track

    totalime = 0
    totalmeter = 0
    maxspeed = 0
    allwatts = 0
    maxwatts = 0
    allspeed = 0
    allpace = 0
    maxpace = 0


    nowtime = jm.clock(starttime,2)
    
    pace = jm.randPace()

    Under_maxspeed = random.uniform(2, config.speedv[1])

    speed = jm.randSpeed(Under_maxspeed)
    watts = jm.randWatts()


    wholeN = len(realtrac)

    
    #创建tcx轨迹
    for i in range(0, wholeN):
        if i == 0:
            dtime = 0
        else:
            speed = jm.randSpeed(Under_maxspeed)
            ds = jm.distance(realtrac[i], realtrac[i-1])
            dtime = ds/speed
            totalime += dtime
            totalmeter += ds
            maxspeed = max(maxspeed,speed)
            pace = jm.randPace()
            watts = jm.randWatts()
            allwatts += watts
            allspeed += speed
            allpace += pace
            maxpace = max(maxpace,pace)
            maxwatts = max(maxwatts,watts)
    
        if totalmeter >= dist:
            break
        
        nowtime = jm.clock(nowtime,round(dtime,2))
        track = ft.trackpoint(nowtime,intTstr(realtrac[i]),str(pace),str(round(speed,2)),str(watts))
        root.find("Activities").find("Activity").find("Lap").find("Track").append(track)
    
    #更新tcx数据框架
    avspeed = round(allspeed/(i+1),2)
    avwatts = round(allwatts/(i+1),2)
    avpace = round(allpace/(i+1),2)
    totalime = round(totalime,2)
    totalmeter = round(totalmeter,2)
    maxspeed = round(maxspeed,2)
    calorie = int(totalmeter/1000*jm.randCalorie())

    root.find("Activities").find("Activity").find("Lap").find("TotalTimeSeconds").text = str(totalime)
    root.find("Activities").find("Activity").find("Lap").find("DistanceMeters").text = str(totalmeter)
    root.find("Activities").find("Activity").find("Lap").find("MaximumSpeed").text = str(maxspeed)
    root.find("Activities").find("Activity").find("Lap").find("Calories").text = str(calorie)

    root.find("Activities").find("Activity").find("Lap").find("Extensions").find("ns3:LX").find("ns3:AvgSpeed").text = str(avspeed)
    root.find("Activities").find("Activity").find("Lap").find("Extensions").find("ns3:LX").find("ns3:AvgRunCadence").text = str(avpace)
    root.find("Activities").find("Activity").find("Lap").find("Extensions").find("ns3:LX").find("ns3:AvgWatts").text = str(avwatts)
    root.find("Activities").find("Activity").find("Lap").find("Extensions").find("ns3:LX").find("ns3:MaxWatts").text = str(maxwatts)
    root.find("Activities").find("Activity").find("Lap").find("Extensions").find("ns3:LX").find("ns3:MaxRunCadence").text = str(maxpace)

    formatroot = ft.formatxml(root)
    ft.createfile(xmlstr = formatroot,filepath = config.mainpath+"/"+filename+".tcx")
    tcx.tcx_to_fit(config.mainpath+"/"+filename+".tcx",config.fitpath+"/"+filename+".fit")



if __name__ == '__main__':

    year_moth_day = input("请输入开始日期（格式：xxxx-xx-xx）：")
    year_last_day = input("请输入结束日期（格式：xxxx-xx-xx）：")
    year_last_day = jm.clock_day(year_last_day,1)
    realtrack_stander = tm.track_run(config.standerpos)
    realtrack_stander  = jm.bd09_to_wgs84_group(realtrack_stander)

    while year_moth_day != year_last_day:
        starttime = year_moth_day+"T"+jm.rand_time()
        realtrack = tm.track_gtroup(realtrack_stander,6)
        runStander(config.namespace,starttime,realtrack,config.sportkind,jm.randDist(),"run"+year_moth_day)
        print("已生成"+year_moth_day+"的运动数据")
        year_moth_day = jm.clock_day(year_moth_day,1)
    
        
