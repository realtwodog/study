import requests
import config
import json




#文件上传
def filePostUp(filepath,apikey,purpose):
    url = "https://open.bigmodel.cn/api/paas/v4/files"
    file = { "file": open(filepath, 'rb') }
    payload = { "purpose": purpose }
    headers = {"Authorization": "Bearer "+apikey}

    response = requests.post(url, data=payload,files=file,  headers=headers)

    return response.json()


#文件删除
def filePostDel(fileid,apikey):
    url = "https://open.bigmodel.cn/api/paas/v4/files/"+fileid
    headers = {"Authorization": "Bearer "+apikey}

    response = requests.delete(url,headers=headers)

    return response.json()


#文件列表
def filePostList(apikey):
    url = "https://open.bigmodel.cn/api/paas/v4/files"


    paramfilelist = {
        "purpose": "voice-clone-input"
    }
    headers = {"Authorization": "Bearer "+apikey}

    response = requests.get(url,headers=headers,params=paramfilelist)

    return response.json()


if __name__ == '__main__':
    apikey = config.APIkey
    filepath = input("输入文件路径(输入enter查看文件列表,del删除文件):")
    

    if filepath == "enter":
        purpose = input("输入文件用途(batch, code-interpreter, agent, voice-clone-input):")
        print("查看文件列表")
        jsondata = filePostList(apikey)
        print(jsondata)

    elif filepath == "del":
        fileid = input("输入要删除的文件id:")
        jsondata = filePostDel(fileid,apikey)
        print(jsondata)
    
    else :
        print("你输入的文件路径为:",filepath)
        purpose = input("输入文件用途(batch, code-interpreter, agent, voice-clone-input):")
        jsondata = filePostUp(filepath,apikey,purpose)
        print(jsondata)

    filename = input("输入保存的json文件名，不含扩展名(输入esc不保存):")
    if filename != "esc":
        with open("./filejson/"+filename+".json", "w") as f:
            json.dump(jsondata, f, ensure_ascii=False, indent=4)



