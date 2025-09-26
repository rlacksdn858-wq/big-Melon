# MusicReply.py 
"""
2022-06-27 최형수 멜론 댓글내용 크롤링
"""
import json
import bs4
import re
import json
import csv
import time
import json
import random
import requests
import pandas as pd
import urllib.request
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
# MusicReply.py 



day = ["20220530"]


#==============================================
#멜론 댓글내용 크롤링
#==============================================
def NewsongId(date):
    csvr = pd.read_csv('C:\Temp\멜론_음악정보.csv',encoding="euc-kr")
    #print(csvr)
    csvr = csvr["음악번호"]
    lcsv = []
    for i in range(0,len(csvr)):    
        lcsv.insert(i,csvr[i])
        cs = GetMelon(str(lcsv[i]))
        print("cs:" + cs)
        CsvSave(cs) #csv파일에 저장
    #print(lcsv)
def CsvSave(total):    
    date = "\n댓글 수=" + total
    print(date) # 들어가는 데이터 확인
    print("="*30)
    f = open("멜론_음악정보.csv","a", newline="", encoding='utf-8-sig')
    Wr = csv.writer(a)

    for i in total:
        # 한줄씩 써 내려감
        Wr.writerow(i)
    
def GetMelon(songID):
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    
    replayText = ""
    
    for page in range(1,1000) :
        print("melon page:" + str(page))
        
        url = "https://cmt.melon.com/cmt/api/api_listCmt.json"
        param = "" 
        param = param + "callback=&"
        param = param + "_method=GET&cmtPocType=pc.web&pocId=WP10&chnlSeq=103"
        param = param + "&contsRefValue=" + songID
        param = param + "&totalCnt=100000&validCnt=100000&startSeq=128016762&"
        param = param + "pageSize=10&"
        param = param + "pageNo=" + str(page)
        param = param + "&sortType=0&srchType=2&srchWord="
        
        url = url + "?" + param
        response = requests.post(url,headers=agent_head)
        #print(response.text)
        try :
            json_data = json.loads(response.text)
            #print(json_data)
            list = json_data["result"]["cmtList"]
        except :
            break
        count = 0
        for item in list :
            try:
                print(item["cmtInfo"]["cmtCont"])
                replayText = replayText + item["cmtInfo"]["dsplyDate"].strip()
                replayText = replayText + item["cmtInfo"]["cmtCont"].strip()
            except:
                replayText = "";
            print(songID)
            replayText = replayText + "\n<댓글내용>\n"
            count = count + 1
        if count == 0 : break
    return replayText



for date in day:
    NewsongId(date)


f.close()



