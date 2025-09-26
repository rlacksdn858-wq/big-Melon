# MusicReply.py 
"""
2022-06-27 최형수 멜론 댓글내용 크롤링
"""
import os
import chardet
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

 
def GetMelon(songID):
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    
    replayText = ""

    f = open("최형.csv","a",encoding='utf-8-sig')
    
    for page in range(1,1000) :
        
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
        print(url)
        print("=" * 50)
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
                replayText = item["cmtInfo"]["dsplyDate"].strip()
                replayText = replayText + "@%@" + songID + "@%@" + item["cmtInfo"]["cmtCont"].strip()
            except:
                replayText = item["cmtInfo"]["dsplyDate"].strip()+ "@%@" + songID + "@%@"+ item["cmtInfo"]["dsplyDate"].strip()
            count = count + 1
            meldate  = replayText.split("@%@")[0]
            meldate  = meldate.replace("\n", "") 
            melid    = replayText.split("@%@")[1]
            melid    = melid.replace("\n", "")
            melcmt   = replayText.split("@%@")[2]
            melcmt   = melcmt.replace("\n", "")
        if count == 0 : break
        #print(meldate)
        #print(melid)
        #print(melcmt)
        
        f.write(meldate + "," + melid + "," + melcmt + "\n")
        
    f.close()


#==============================================
#멜론 댓글내용 크롤링
#==============================================

csvr = pd.read_csv('C:\Temp\멜론_음악정보.csv',encoding="euc-kr")
#print(csvr)
csvr = csvr["음악번호"]
#print(csvr)

for i in range(0,len(csvr)):    
    #print(csvr[i])
    cs = GetMelon(str(csvr[i]))   
    #print("cs:" + cs)


