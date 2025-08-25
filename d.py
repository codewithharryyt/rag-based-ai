import requests
import os
import json

def create_embedding(text):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text
    })

    print(r.json())



jsons = os.listdir("jsons") 
print(jsons)
my_dicts = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
        content = json.load(f)
        text_list = [c['text'] for c in content['chunks']]
        e = create_embedding(text_list)
    for chunk in content['chunks']:
        chunk['chunk_id'] = chunk_id
        chunk_id += 1
        my_dicts.append(chunk) 
    break
 
# a = create_embedding("Cat sat on the mat")
# print(a)