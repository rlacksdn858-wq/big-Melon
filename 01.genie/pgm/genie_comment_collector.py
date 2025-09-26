# geniecomment.py 
import urllib.request
import json
import bs4
import pandas as pd
import requests 
import re
import requests 
from bs4 import BeautifulSoup
import csv
import requests 
from bs4 import BeautifulSoup
import json

f = open("Geniecom.csv", "w")
f.write("음악번호 ,댓글내용\n")

#day = ["20220103", "20220110", "20220117", "20220124", "20220131", "20220207" , "20220214" , "20220221" , "20220228" ,"20220307" ,"20220314" ,"20220321" ,"20220328" ,"20220404", "20220411", "20220418" ,"20220425","20220502", "20220509", "20220516", "20220523", "20220530"]
day = ["20220530"]
#==============================================
#지니뮤직 댓글 조회
#==============================================

def NewsongId(date):
    csvr = pd.read_csv('D:\지니\지니_음악정보.csv',encoding="euc-kr")
    #print(csvr)
    csvr = csvr["음악번호"]
    lcsv = []
    for i in range(0,len(csvr)):    
        lcsv.insert(i,csvr[i])
        cs = GetGenie(str(lcsv[i]))
        #print("cs:" + cs)
        #print(str(lcsv[i]))
        no = str(lcsv[i])
        #CsvSave(no,cs) #csv파일에 저장
    #print(lcsv)
    
def CsvSave(no,date,note):    
    data = "\n음악번호=" + no + "\n댓글 내용=" + note
    #print(date) # 들어가는 데이터 확인
    #print("="*30)
    f = open("Giniecomment14.csv","a", newline="", encoding='utf-8-sig')
    wr = csv.writer(f)
    wr.writerow([no,date,note])
    

def GetGenie(songID):
    groupID = ""
    
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    url = "https://www.genie.co.kr/detail/songInfo?xgnm=" + songID
    replayText = ""
    for page in range(1,1000) :
        
        
        print("genie page:" + str(page))
        url = "https://www.genie.co.kr/api/replyList"
        param = "" 
        param = param + "pg=" + str(page)
        param = param + "&pgsize=15&rpt=SONG_ID&rpti=" + songID
        param = param + "&prs=0&unm="
        
        
        url = url + "?" + param
        response = requests.post(url,headers=agent_head)
        #print(response.text)
        try :
            json_data = json.loads(response.text)
            #print(json_data)
            list = json_data["DataSet"]["DATA"]
        except :
            break            
        count = 0
        for item in list :
            print(item["COMMENTS"])
            replayText = replayText + item["REG_DT"].strip()
            replayText = replayText + item["COMMENTS"].strip()
            replayText = replayText + "\n<=====================================================>\n"
            
            CsvSave(songID,str(item["REG_DT"].strip()),str(item["COMMENTS"].strip()))
            count = count + 1
        if count == 0 : break

          
    return replayText
    
for date in day:
    NewsongId(date) #해당 함수에 날짜 입력
    
    
f.close()



