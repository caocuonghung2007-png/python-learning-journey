import requests
import json
base_url = "https://itunes.apple.com/search"

#Tại sao lại có phần này? 
#Đây là cách tiện hơn so với việc ghi một hàng dài khi muốn requests nếu không làm cách này thì nó sẽ như sao: 
# ngăn cách nhau bằng dấu "?" và nói với nhau bằng dấu "&"
#url = "https://itunes.apple.com/search?name=taylor swift&limit=5"
my_params = {
    "name": "taylor swift",
    "limit": 5,
}
print("Đang tìm kiếm trên iTunes...")
response = requests.get(base_url, params = my_params) #Chú ý params
data = response.json()
song_list = data["results"]
for song in song_list:
    print(song["trackName"])
