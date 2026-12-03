import requests
import config


#复刻音色
def cloneSD(text,inputtext,voicename,fileID):
    url = "https://open.bigmodel.cn/api/paas/v4/voice/clone"
    payload = {
        "model": "cogtts-clone",
        "voice_name": voicename,
        "text": text,
        "input": inputtext,
        "file_id": fileID,
        "request_id": config.requstId
    }
    headers = {
        "Authorization": "Bearer " + config.APIkey,
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    return response.json()



#列出当前已有音色
def cloneSDlist():
    url = "https://open.bigmodel.cn/api/paas/v4/voice/list"

    headers = {"Authorization": "Bearer " + config.APIkey}
    params = {
        "voiceName": "twodog_jarvis"
        
    }

    response = requests.get(url, headers=headers, params=params)

    return response.json()


if __name__ == "__main__":
    text = "你好，先生"
    inputtext = "Hello,I am jarvis"
    voicename = "twodog_jarvis"
    fileID = "1762838537043-558898ac23f44c0c9f57189ca0f4f944.mp3"


    #response = cloneSD(text=text,inputtext=inputtext,voicename=voicename,fileID=fileID)
    response = cloneSDlist()
    print(response)