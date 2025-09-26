# meloncomment.py 
import urllib.request
import bs4
import pandas as pd
import requests 
import re
import requests 
from bs4 import BeautifulSoup
import csv
import json
import date as mdate
#day = ["20220103", "20220110", "20220117", "20220124", "20220131", "20220207" , "20220214" , "20220221" , "20220228" ,"20220307" ,"20220314" ,"20220321" ,"20220328" ,"20220404", "20220411", "20220418" ,"20220425","20220502", "20220509", "20220516", "20220523", "20220530"]
day = ["20220530"]

def CsvSave(total):    
    date = "\n댓글 수=" + total
    print(date) # 들어가는 데이터 확인
    print("="*30)
    f = open("멜론_음악정보.csv","a", newline="", encoding='utf-8-sig')
    wr = csv.writer(f)
    wr.writerow([total])

def MelonDate(date):
    url = "https://www.melon.com/chart/week/index.htm?classCd=GN0000&moved=Y&startDay=" + str(date)
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    response = requests.get(url,headers=agent_head)
    
    soup = bs4.BeautifulSoup(response.text,"html.parser")
    #content = soup.select("tbody>tr")[0]["trackid"] #코드만 추출
    a = []
    for i in range(0,100) :
        content = soup.select("tbody>tr")[i]["trackid"] #코드만 추출
        a.insert(i,content) #코드를 리스트 안에 넣는다.
        totalComment = GetMelon(a[i]) #댓글 총 합을 구하는 함수에 코드 리스트를 넣는다
        #print("totalComment:" + totalComment)
        #print("singer:" + singer)
        #print(titles)
        CsvSave(totalComment) #csv파일에 저장
    #print(a)







#==============================================
#멜론 댓글 조회
#==============================================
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
            #print(item["cmtInfo"]["cmtCont"])
            replayText = replayText + item["cmtInfo"]["cmtCont"].strip()
            replayText = replayText + "\n<댓글>\n"
            count = count + 1
        if count == 0 : break
    return replayText


for date in day:
   MelonDate(date) #해당 함수에 날짜 입력


