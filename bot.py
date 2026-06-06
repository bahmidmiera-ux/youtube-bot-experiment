import requests
import random
import time

# এখানে আপনার প্রক্সি লিস্ট দিন (IP:Port)
# ফ্রি প্রক্সি লিস্টের জন্য: https://free-proxy-list.net/
proxy_list = [
    "http://103.152.12.1:8080",
    "http://185.199.229.156:7492",
    "http://45.163.26.1:999"
]

video_url = "https://youtu.be/TTXH9nodyo0?si=evIU1QE9M6OepN1a" # এখানে আপনার ভিডিও আইডি দিন

def send_request():
    proxy = {"http": random.choice(proxy_list)}
    try:
        response = requests.get(video_url, proxies=proxy, timeout=5)
        if response.status_code == 200:
            print(f"[SUCCESS] ভিউ রিকোয়েস্ট সফল হয়েছে, প্রক্সি: {proxy}")
        else:
            print(f"[FAILED] রিকোয়েস্ট ব্লক হয়েছে, স্ট্যাটাস কোড: {response.status_code}")
    except:
        print("[ERROR] প্রক্সি কাজ করছে না বা কানেকশন টাইমআউট হয়েছে।")

print("--- এক্সপেরিমেন্ট শুরু হচ্ছে ---")
for i in range(1, 10):
    send_request()
    time.sleep(random.uniform(2, 5)) # মানুষের মতো বিরতি
