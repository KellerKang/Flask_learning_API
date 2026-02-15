import requests
res=requests.post(
    url="http://127.0.0.1:5000/bili",
    json={"ordered_string":"1234567788"}
)
print(res.json())