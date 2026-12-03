import json

#写入数据到json文件
def writejson(filepath,data):
    with open(filepath, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

#从json文件读取数据
def readjson(filepath):
    with open(filepath, "r") as f:
        data = json.load(f)
    return data



if __name__ == "__main__":
    import config
    #writejson(config.mainpath+"/cs.json",config.standerpos)  
    print(readjson(config.mainpath+"/cs.json"))