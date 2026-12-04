import requests
import time
import threading


# Senkron veri çekme
def get_data_sync(urls):
    st = time.time()
    json_array = []

    for url in urls:
        json_array.append(requests.get(url).json())

    et = time.time()
    elapsed_time = et - st

    print("Execution time:", elapsed_time, "seconds")
    return json_array


# Thread sınıfı
class ThreadingDownloader(threading.Thread):
    json_array = []

    def __init__(self, url):
        super().__init__()
        self.url = url

    def run(self):
        response = requests.get(self.url)
        self.json_array.append(response.json())


# Threading ile veri çekme
def get_data_threading(urls):
    st = time.time()
    threads = []

    for url in urls:
        t = ThreadingDownloader(url)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()
        print(t)

    et = time.time()
    elapsed_time = et - st

    print("Execution time:", elapsed_time, "seconds")


urls = ["https://postman-echo.com/delay/3"] * 10

# Senkron çalıştırmak için:
# get_data_sync(urls)

# Threading ile çalıştırmak için:
get_data_threading(urls)  # 5.25927996635437 seconds sürdü


#threading'in asıl kazancı bekleme sürelerini üst üste bindirmek
#Python'da threading özellikle requests, dosya işlemleri, API çağrıları gibi I/O ağırlıklı işlerde faydalıdır
#requests → İnternetten/API'den veri almak veya HTTP isteği göndermek için kullanılır.
#threading → Birden fazla işi bekleme sürelerini üst üste bindirerek eşzamanlı ilerletmek için kullanılır.







