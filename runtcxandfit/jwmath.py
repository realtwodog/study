import math
import random
from datetime import datetime, timedelta, timezone
import config

x_pi = 3.14159265358979324 * 3000.0 / 180.0
pi = 3.1415926535897932384626
a = 6378245.0
ee = 0.00669342162296594323


#计算两个点间的距离
def distance(pos1, pos2):
    # 地球半径（单位：米）
    R = 6371000

    # 将经纬度转换为弧度
    lat1_rad = math.radians(pos1[1])
    lon1_rad = math.radians(pos1[0])
    lat2_rad = math.radians(pos2[1])
    lon2_rad = math.radians(pos2[0])

    # 计算经纬度差
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    # 应用haversine公式
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    # 计算距离
    distance = R * c
    return distance


#生成随机时间
def rand_time():
    starth = random.choice(config.start_h)
    startmin = random.randint(config.start_min[0],config.start_min[1])
    starts = random.randint(config.start_s[0],config.start_s[1])
    starttime = starth+":"+str(startmin)+":"+str(starts)+"Z"
    return starttime

#生成随机步频   
def randPace():
    return random.randint(config.pacev[0], config.pacev[1])

#生成随机距离   
def randDist():
    return random.randint(config.distv[0], config.distv[1])

# 生成随机速度
def randSpeed(max):
    return random.uniform(config.speedv[0], max)

#随机每公里消耗卡路里
def randCalorie():
    return random.randint(config.caloriev[0], config.caloriev[1])

#随机功率
def randWatts():
    return random.randint(150, 300)



#创建随机轨迹
def tracRand(standerTrack,startpos,face):
    Max = len(standerTrack)
    randTrack = []
    for i in range(startpos, Max):
        randTrack.append(standerTrack[i])
    for i in range(0, startpos):
        randTrack.append(standerTrack[i])
    for i in range(0, Max):
        randTrack[i] = (randTrack[i][0]+random.uniform(-config.randth, config.randth)
                        ,randTrack[i][1]+random.uniform(-config.randth, config.randth))

    if face:
        randTrack.reverse()
        
    return randTrack



#自定义时钟秒制
def clock(starttime, dtime):

    dt = datetime.strptime(starttime, "%Y-%m-%dT%H:%M:%SZ")
    
    dt = dt.replace(tzinfo=timezone.utc)
    new_dt = dt + timedelta(seconds=dtime)
    
    return new_dt.strftime("%Y-%m-%dT%H:%M:%SZ")


#自定义时钟日制
def clock_day(starttime, dtime):

    dt = datetime.strptime(starttime, "%Y-%m-%d")
    
    dt = dt.replace(tzinfo=timezone.utc)
    new_dt = dt + timedelta(days=dtime)
    
    return new_dt.strftime("%Y-%m-%d")


# 坐标转换模块--------------------------------------------------------
def bd09_to_gcj02(bd_lon, bd_lat):
   x = bd_lon - 0.0065
   y = bd_lat - 0.006
   z = math.sqrt(x * x + y * y) - 0.00002 * math.sin(y * x_pi)
   theta = math.atan2(y, x) - 0.000003 * math.cos(x * x_pi)
   gg_lng = z * math.cos(theta)
   gg_lat = z * math.sin(theta)
   return gg_lng, gg_lat


def gcj02_to_wgs84(lng, lat):
   dlat = transformlat(lng - 105.0, lat - 35.0)
   dlng = transformlng(lng - 105.0, lat - 35.0)
   radlat = lat / 180.0 * pi
   magic = math.sin(radlat)
   magic = 1 - ee * magic * magic
   sqrtmagic = math.sqrt(magic)
   dlat = (dlat * 180.0) / ((a * (1 - ee)) / (magic * sqrtmagic) * pi)
   dlng = (dlng * 180.0) / (a / sqrtmagic * math.cos(radlat) * pi)
   mglat = lat + dlat
   mglng = lng + dlng
   return lng * 2 - mglng, lat * 2 - mglat
def transformlat(lng, lat):
   ret = -100.0 + 2.0 * lng + 3.0 * lat + 0.2 * lat * lat + \
         0.1 * lng * lat + 0.2 * math.sqrt(abs(lng))
   ret += (20.0 * math.sin(6.0 * lng * pi) + 20.0 *
           math.sin(2.0 * lng * pi)) * 2.0 / 3.0
   ret += (20.0 * math.sin(lat * pi) + 40.0 *
           math.sin(lat / 3.0 * pi)) * 2.0 / 3.0
   ret += (160.0 * math.sin(lat / 12.0 * pi) + 320 *
           math.sin(lat * pi / 30.0)) * 2.0 / 3.0
   return ret
def transformlng(lng, lat):
   ret = 300.0 + lng + 2.0 * lat + 0.1 * lng * lng + \
         0.1 * lng * lat + 0.1 * math.sqrt(abs(lng))
   ret += (20.0 * math.sin(6.0 * lng * pi) + 20.0 *
           math.sin(2.0 * lng * pi)) * 2.0 / 3.0
   ret += (20.0 * math.sin(lng * pi) + 40.0 *
           math.sin(lng / 3.0 * pi)) * 2.0 / 3.0
   ret += (150.0 * math.sin(lng / 12.0 * pi) + 300.0 *
           math.sin(lng / 30.0 * pi)) * 2.0 / 3.0
   return ret

# 百度坐标转换为WGS84坐标
def bd09_to_wgs84(bd_lon, bd_lat):
   lon, lat = bd09_to_gcj02(bd_lon, bd_lat)
   return gcj02_to_wgs84(lon, lat)


#坐标转化模块--------------------------------------------------------

def bd09_to_wgs84_group(pos):
    for i in range(0, len(pos)):
        pos[i] = (bd09_to_wgs84(pos[i][0], pos[i][1])[0],bd09_to_wgs84(pos[i][0], pos[i][1])[1])
    return pos

if __name__ == '__main__':
    #print(bd09_to_wgs84_group([(120.478667,36.118344)]))
    #print(distance((70.0001,0),(70,0)))
    print("jwmath.py作为主程序运行")