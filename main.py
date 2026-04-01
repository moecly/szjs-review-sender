import requests
import uuid
import random
from concurrent.futures import ThreadPoolExecutor, as_completed

url = "https://sojump.cn-hangzhou.log.aliyuncs.com/logstores/activitypostdata/track"

proxies = {
    "http": "http://127.0.0.1:10808",
    "https": "http://127.0.0.1:10808",
}

base_payload = {
    "__logs__": [
        {
            "a": "",
            "nonce": "",
            "type": "3",
            "pd": "1$1}2$市属院校‐深圳市‐深圳技师学院}3$（2）电工电子类‐电子技术应用}4$1}5$2}6$1}7$2}8$3}9$2}10$3}11$7}12$-3}13$-3}14$-3}15$-3}16$-3}17$-3}18$-3}19$-3}20$-3}21$-3}22$-3}23$-3}24$-3}25$-3}26$-3}27$-3}28$-3}29$-3}30$-3}31$-3}32$-3}33$-3}34$-3}35$-3}36$-3}37$-3}38$-3}39$-3}40$-3}41$-3}42$-3}43$-3}44$2}45$-3}46$8^把专业技能教好再说，老师都是混子}47$1!5,2!5,3!5,4!5,5!5,6!5,7!5,8!5,9!5,10!5}48$14^把专业技能教好再说，上课老师都是混子}49$5}50$5}51$5}52$1!5,2!5,3!5,4!5,5!5,6!5,7!5}53$1|2|3|4|5|6|7|8|9|10|11^把专业技能教好再说，上课老师都是混子}54$1|2|3|4|5|6|7|8^把专业技能教好再说，上课老师都是混子}55$把专业技能教好再说，上课老师都是混子"
        }
    ]
}

headers = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}

success = 0
fail = 0
lock = __import__("threading").Lock()
log_file = open("request_log.txt", "w", encoding="utf-8")

def send_request(i):
    payload = {
        "__logs__": [
            {
                "a": str(random.randint(100000000, 999999999)),
                "nonce": str(uuid.uuid4()),
                "type": "3",
                "pd": base_payload["__logs__"][0]["pd"]
            }
        ]
    }
    try:
        response = requests.post(url, json=payload, headers=headers, proxies=proxies, timeout=10)
        if response.status_code == 200:
            return i, True, f"[{i}] Success (a={payload['__logs__'][0]['a']})"
        else:
            return i, False, f"[{i}] Failed: status {response.status_code}"
    except Exception as e:
        return i, False, f"[{i}] Error: {e}"

with ThreadPoolExecutor(max_workers=10) as executor:
    futures = {executor.submit(send_request, i + 1): i + 1 for i in range(1000)}
    for future in as_completed(futures):
        idx, ok, msg = future.result()
        with lock:
            if ok:
                success += 1
            else:
                fail += 1
            print(msg)
            log_file.write(msg + "\n")
            if (success + fail) % 100 == 0:
                log_file.flush()
                print(f"Progress: {success + fail}/1000 (success: {success}, fail: {fail})")

log_file.write(f"\nDone! Total: 1000, Success: {success}, Fail: {fail}\n")
log_file.close()
print(f"\nDone! Total: 1000, Success: {success}, Fail: {fail}")
print("Log saved to request_log.txt")
