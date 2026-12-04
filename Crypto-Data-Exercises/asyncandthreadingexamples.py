import requests
import time    # yaptığımız işlem ne kadar sürüyor onu denetlemek için
import threading # diğer ders kullanılacak
def get_data_sync(urls):
    st=time.time()       # çalışıldığı an
    json_array=[]
    for url in urls:
        json_array.append(requests.get(url).json())
    et=time.time()       # çalışıldığı an
    elapsed_time=et-st
    print("Execution time:",elapsed_time,"seconds")
    return json_array


urls=["https://postman-echo.com/delay/3"]*10#her bir işlem 3 saniye sürsün ve

                                                 # bunu 10 defa tekrarla bu url bu sayfanın
get_data_sync(urls)  # "37.33628964424133 seconds " sürdü


