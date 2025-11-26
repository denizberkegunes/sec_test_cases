count = 0
count_lock = threading.Lock()
stop_event = threading.Event()

def flood():
    global count
    while not stop_event.is_set():
        try:
            response = requests.get(url, headers=headers)
            with count_lock:
                count += 1
            print(f"[{threading.current_thread().name}] Status: {response.status_code}")
        except Exception as e:
            print(f"[{threading.current_thread().name}] Hata: {e}")

# 5 thread başlat
threads = []
for i in range(5):
    t = threading.Thread(target=flood, name=f"FloodThread-{i+1}")
    threads.append(t)
    t.start()

# 10 saniye bekle
time.sleep(10)
stop_event.set()

# Thread'lerin bitmesini bekle
for t in threads:
    t.join()

print(f"\nToplam istek sayısı: {count}")