import requests
import config

def is_chinese(char):
   return '\u4e00' <= char <= '\u9fff'

# 调用cogtts生成语音
def postSound(text,path):
    url = "https://open.bigmodel.cn/api/paas/v4/audio/speech"

    textnew = []
    for i in range(len(text)):
        if is_chinese(text[i]):
            textnew.append(text[i])
        else:
            textnew.append(",")

    payload = {
        "model": "cogtts",
        "input": text,
        "voice": "889f9b35-5259-571a-8427-df919ac3a880",
        "speed": 1.5,
        "response_format": "wav",
        "watermark_enabled": False
    }
    headers = {
        "Authorization": "Bearer "+config.APIkey,
        "Content-Type": "application/json"
    }

    response = requests.post(url,json = payload,headers = headers)
    soundf = response.content

    with open(path,'wb') as f:
        f.write(soundf)


#将音频转换为文本
def soundintotext(path):

    url = "https://open.bigmodel.cn/api/paas/v4/audio/transcriptions"

    files = { "file": open(path, 'rb') }
    payload = {
        "model": "glm-asr",
        "temperature": "0.15",
        "stream": "false",
        "request_id": config.requstId,
        "user_id": config.user_id
    }
    headers = {"Authorization": "Bearer "+config.APIkey}    

    response = requests.post(url, data=payload, files=files, headers=headers)

    return response.json()





if __name__ == "__main__":
    pass
