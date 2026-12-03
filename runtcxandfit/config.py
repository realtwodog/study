mainpath = "./runpathtcx"
fitpath = "./fitdata"
namespace ={ 
    
  "schemaSchemaLocation":"http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2 http://www.garmin.com/xmlschemas/TrainingCenterDatabasev2.xsd",
  "xmlns:ns5":"http://www.garmin.com/xmlschemas/ActivityGoals/v1",
  "xmlns:ns3":"http://www.garmin.com/xmlschemas/ActivityExtension/v2",
  "xmlns:ns2":"http://www.garmin.com/xmlschemas/UserProfile/v2",
  "xmlns":"http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2",
  "xmlns:xsi":"http://www.w3.org/2001/XMLSchema-instance",
  "xmlns:ns4":"http://www.garmin.com/xmlschemas/ProfileExtension/v1"
}

standerpos = [(120.484192,36.123963),(120.485071,36.123976),(120.484999,36.124681),(120.484191,36.124675)]


sportkind = "Running"

randth = 0.00002


#速度范围（单位：米/秒）
speedv = [2,4]



#每公里消耗卡路里范围
caloriev = [35,60]

#开始时间随机范围
start_h = ["06","12","18","21"]
start_min = [0,59]
start_s = [0,59]


#运动距离随机范围
distv = [2000,2200]

#步频范围（单位：次/分）
pacev = [100,170]


