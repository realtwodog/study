import config
import json

url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

def getReply(string):
    cotentjson= {
        "payload": {
            "model": config.ai_model,
            "messages": [
                {
                    "role": "system",
                    "content": config.character
                },
                {
                    "role": "user",
                    "content": string
                },
                {
                    "role": "tool",
                    "content": "调用open_close_app函数可以打开或关闭指定应用,调用mouseHand函数可以控制鼠标位置和点击,调用inputText函数可以输入文本,调用keyHand函数可以模拟键盘操作",
                    "tool_call_id" : "twodog_tools"
                }
                ],
            "temperature": 0.6,
            "stream": False,
            "tools":[
                {
                    "type": "function",
                    "function": {
                    "name": "open_close_app",
                    "description": "打开或关闭卡拉彼丘",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "state": {
                                "type": "boolean",
                                "description": "true为启动,false为关闭"
                            },
                            "appname":{
                                "type": "string",
                                "description": config.apptools
                            }
                        },
                        "required": [
                            "state"
                        ]
                    }
                 }
                },
                {
                    "type": "function",
                    "function": {
                    "name": "mouseHand",
                    "description": "控制鼠标位置和点击",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "mousepos": {
                                "type": "array",
                                "description": "鼠标位置,格式为[x,y],x为水平坐标(0-1919),y为垂直坐标(0-1079),[0,0]为左上角"
                            },
                            "clickflag":{
                                "type": "boolean",
                                "description": "是否点击"
                            },
                            "button":{
                                "type": "string",
                                "description": "点击按钮,可以是'left'(左键),'right'(右键)"
                            }
                        },
                        "required": [
                            "mousepos",
                            "clickflag",
                            "button"
                        ]
                    }
                 }
                },
                {
                    "type": "function",
                    "function": {
                    "name": "inputText",
                    "description": "输入文本",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "text": {
                                "type": "string",
                                "description": "要输入的文本"
                            },
                            "stream":{
                                "type": "boolean",
                                "description": "是否流式输出,true为流式输出,false为非流式输出,流式输出时只能打印英文,默认false"
                            }
                        },
                        "required": [
                            "text",
                            "stream"
                        ]
                    }
                    
                   }
                },
                {
                    "type": "function",
                    "function": {
                    "name": "keyHand",
                    "description": "模拟键盘操作",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "key": {
                                "type": "string",
                                "description": "要模拟的键盘按键,可以是‘enter’(回车),‘space’(空格),‘backspace’(删除)"
                            }
                        },
                        "required": [
                            "key"
                        ]
                    }
                    
                   }
                },
            ],

            "request_id": config.requstId,
            "user_id": config.user_id

        },
        "headers": {
            "Authorization": "Bearer " + config.APIkey,
            "Content-Type": "application/json"
        }
    }
    return cotentjson


def getReplyjson(jsondata):
    with open("./response.json","w",encoding="utf-8") as f:
        json.dump(jsondata, f, ensure_ascii=False, indent=4)
