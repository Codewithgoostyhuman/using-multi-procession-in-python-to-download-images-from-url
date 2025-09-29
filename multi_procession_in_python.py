
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from encodings import latin_1
import multiprocessing
import requests
import time
import threading
import concurrent.futures
#today i am learning about multi-processing

def downloadFile(url , name):
    print(f"Started downloading {name}.jpg")
    response = requests.get(url)
    with open(f"{name}.jpg","wb") as img:
        img.write(response.content)


if __name__ == "__main__":
    time1 = time.perf_counter()
    url = "https://picsum.photos/3000/2000"
    #method 1 using multiprocessing module
    """pros =[]
    for i in range(51):
 
        time1 = time.perf_counter()
        img = multiprocessing.Process(target= downloadFile , args = [url , i ])
        img.start()
        pros.append(img)
        time2 = time.perf_counter()
        print(f"Finished downloading {i}.jpg in {time2-time1} seconds",end = '\n')"""
    #method 2 using concurrent.futures module
    with concurrent.futures.ProcessPoolExecutor() as executor:
        l1 = [url for i in range(61)]
        l2 =[i for i in range(61)]
        imgs = executor.map(downloadFile,l1,l2)
        for img in imgs:
            print(f"Results: {img}")
    time2 = time.perf_counter()
    print(f"Finished downloading {i}.jpg in {time2-time1} seconds",end = '\n')