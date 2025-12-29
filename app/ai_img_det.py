import os
import requests
import json

folder_path = "/home/umidjon/Downloads/Telegram Desktop/deepfake"

api_user = '1084437867'
api_secret = "yyxXwQuLZixwf228WaoyZqrKUvgoc74J"

params = {
  'models': 'deepfake',
  'api_user': api_user,
  'api_secret': api_secret
}

for f in os.listdir(folder_path):
    for f2 in os.listdir(f"{folder_path}/{f}"):
        for f3 in os.listdir(f"{folder_path}/{f}/{f2}"):
            img_path = f"{folder_path}/{f}/{f2}/{f3}"
            
            files = {'media': open(img_path, 'rb')}
            r = requests.post('https://api.sightengine.com/1.0/check.json', files=files, data=params)

            output = json.loads(r.text)

            print(output)
            break
        break
    break