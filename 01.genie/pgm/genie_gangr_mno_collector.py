import urllib.request
import json
import bs4
import pandas as pd
import requests 
import re
import requests 
from bs4 import BeautifulSoup
import csv

f = open("Geniejangr.csv", "w")
f.write("장르\n")
day = ["20220103", "20220110", "20220117", "20220124", "20220131", 
       "20220207" ,"20220214" , "20220221" , "20220228" ,"20220307" ,
       "20220314" ,"20220321" , "20220328" ,"20220404", "20220411", 
       "20220418", "20220425", "20220502",  "20220509", "20220516", "20220523", "20220530"]

###############################################################################
#가져올 그 주 날짜를 받는다
def GenieDate(date):
    for item in range(1,3):
        url = "https://www.genie.co.kr/chart/top200?ditc=W&rtm=N&ymd=" + str(date) + "&hh=10&rtm=N&pg=" + str(item)
        agent_head = {
            "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
            "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
        }
        response = requests.get(url,headers=agent_head)
        
        soup = bs4.BeautifulSoup(response.text,"html.parser")
        #content = soup.select("tbody>tr")[0]["trackid"] #코드만 추출
        titles = soup.select("a.title")
        singer = soup.select("a.artist")
        a = []
        for i in range(0,50) :
            content = soup.select("tbody>tr")[i]["songid"] #코드만 추출
            c = titles[i].text
            #print(c)
            d = singer[i].text
            #print(d)
            #print(content)
            a.insert(i,content) #코드를 리스트 안에 넣는다.
            GetGenie(a[i]) #댓글 총 합을 구하는 함수에 코드 리스트를 넣는다
        
    
###############################################################################    

def GetGenie(songID):
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
  
    url = "https://www.genie.co.kr/detail/songInfo?xgnm=" + str(songID)

    response = requests.post(url,headers=agent_head)
    #print(response.text)
    soap  = BeautifulSoup(response.text, "html.parser")
    
    items = soap.select('ul.info-data > li  span.value')
    
    #print(items)
    #print("="*50)    
    """
    for it in items:
        print(it.getText())
        print("="*50)
    """
    print("SongId : " + songID)
    try :
        #singer = items[0].getText()
        #title  = items[1].getText()
        jangre = items[2].getText()
        #if "\n" in singer:
            #singer = singer.split("\n")[0]
        #print("가수:" + singer)
        #print("제목:" + title)
        
        print( jangre)
       # print("="*50)
    except :
        print("ERR")
    #print(list)
    f.write(songID + "," + jangre +" \n")
############################################################################### 


for date in day:
    GenieDate(date) #해당 함수에 날짜 입력


#GetGenie("93763580")

f.close()



