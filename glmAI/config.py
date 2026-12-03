import json
import os

try:
    with open('./config.json', 'r', encoding='utf-8') as file:
        userjsondata = json.load(file)

    APIkey = userjsondata["apikey"]
    requstId = userjsondata["requstId"]
    user_id = userjsondata["user_id"]
    ai_model = userjsondata["ai_model"]
    character = userjsondata["character"]
    apptools = userjsondata['apptools']

except:
    print("\033[31m 请检查config.json文件是否存在\033[0m\n")
    while True:
        print("1. 检查config.json文件是否存在")
        print("2. 退出程序")
        choice = input("请输入您的选择：")
        if choice == "1":
            if os.path.exists('./config.json'):
                print("\033[32m config.json文件存在\033[0m\n")
            else:
                print("\033[31m config.json文件不存在\033[0m\n")
        elif choice == "2":
            os._exit(0)
        else:
            print("\033[31m 请输入正确的选择\033[0m\n")