"""
Created on Fri Jun 24 11:45:22 2022 최형수

멜론 크롤링 해야할것들

산출날짜 노래순위 음악번호 노래제목 가수이름 노래장르 음원순위 댓글갯수
"""

import requests 
import urllib.request
from bs4 import BeautifulSoup
import json
import pandas as pd
import time
import random



#============================노래 코드를 넣으면 댓글 갯수 출력======================
def ComtTotal(code):
    url = f"https://cmt.melon.com/cmt/api/api_loadPgn.json?_method=GET&cmtPocType=pc.web&pocId=WP10&chnlSeq=103&contsRefValue={code}&totalCnt=-1&validCnt=-1&startSeq=-1&pageSize=-1&pageNo=2&sortType=0&srchType=2&srchWord=&_=1655382339231"
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    response = requests.get(url,headers=agent_head)
    
    response = requests.post(url,headers=agent_head)
    json_data = json.loads(response.text)["result"]["pageInfo"]["totalCnt"]
    return json_data
#==============================================================================


#==========================노래 코드를 넣으면 장르 출력============================
def SingType(code):
    url = "https://www.melon.com/song/detail.htm?songId=" + str(code)
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    response = requests.get(url,headers=agent_head)
    soup = BeautifulSoup(response.text,"html.parser")
    content = soup.select("dd")[2].text
    return content
#=============================================================================





f = open("C:\\Temp\\me.csv", "a")
f.write("노래번호,날짜,순위,노래제목,가수명,댓글수,장르\n")

day = ["20220103&endDay=20220109" ,
       "20220110&endDay=20220116" ,
       "20220117&endDay=20220123" ,
       "20220124&endDay=20220130" ,
       "20220131&endDay=20220206" ,
       "20220207&endDay=20220213" ,
       "20220214&endDay=20220220" ,
       "20220221&endDay=20220227" , 
       "20220228&endDay=20220306" ,
       "20220307&endDay=20220313" ,
       "20220314&endDay=20220320" ,
       "20220321&endDay=20220327" ,
       "20220328&endDay=20220403" ,
       "20220404&endDay=20220410" ,
       "20220411&endDay=20220417" ,
       "20220418&endDay=20220424" ,
       "20220425&endDay=20220501" ,
       "20220502&endDay=20220508" ,
       "20220509&endDay=20220515" ,
       "20220516&endDay=20220522" ,
       "20220523&endDay=20220529" ,
       "20220530&endDay=20220605"]
for item in day:
    for page in range(1,2):
        url = "https://www.melon.com/chart/week/index.htm?classCd=GN0000&moved=Y&startDay="+str(item)
        
        agent_head = {
            "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
            "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
        }
        
        response = requests.get(url,headers=agent_head)
        #print(response.text)
        
        #print(response.text)
        soap  = BeautifulSoup(response.text, "html.parser")
        items = soap.select('table > tbody > tr')
        #print(items)
        for tr in items :
            #===========================노래코드 추출============================
            code = tr.select("input")[0]["value"]
            #print(code)
            
            #=================노래코드를 함수에 넣어 댓글 수를 얻는다================
            ctotal = str(ComtTotal(code))
            #print(ctotal)
            
            #==================노래코드를 함수에 넣어 장르를 얻는다==================
            singty = str(SingType(code))
            singty = singty.replace(",","")
            #print(Singty)
            
            
            #===========================가수코드 추출============================
            singcode = str(tr.select("td")[5].select("a")[2])[47:55]
            singcode = singcode.replace(")", "")
            singcode = singcode.replace("'", "")
            singcode = singcode.replace(";", "")
            singcode = singcode.replace('"', "")
            
           
            #===============해당 주의 달을 얻는다. ex)2022.01.03 = 1월============
            enddate   = item[5:6]
            startdate = item[5:6]
            
            #============해당 주의 달이 1월이면 21년 12월달 기사 수를 얻는다==========
            if enddate == "1":
                enddate   = "20211228"
                startdate = "20211201"
            
            #================해당 달에 1을 빼서 전달의 기사 수를 얻는다==============
            else:
                m = int(enddate)-1
                enddate   = str(f"20220{m}28")
                startdate = str(f"20220{m}01")
            #print(tr)
            #print("="* 40)
            td = tr.select('span.rank')
            
            #===========================노래 제목 추출===========================
            title = tr.select('td')[5].select('div')[2].text
            
            #===========================가수명 추출==============================
            singer = tr.select('td')[5].select('div')[3].a.text         
    
            #===========================불필요한 단어 제거========================
            title  = title.replace("19금","")
            title  = title.replace("\n","")
            title  = title.replace(",","")
            singer = singer.replace("\n","")
            singer = singer.replace(",","")
            #print(tr.select('td')[5].select('div')[3].text)
            #print(td[0].text,tr.select('td')[5].select('div')[2].text,tr.select('td')[5].select('div')[3].text)
            
            #===============================날짜 추출===========================
            date = item[0:8]
            
            #===============================순위 추출===========================
            rank   = td[0].text
            title  = str(title)
            singer = str(singer)
            
            f.write(code + "," +date + "," + rank + "," + title + "," + singer + "," + ctotal + "," + singty +"\n")

            print("노래번호=",code)
            print("날짜=",date)
            print("순위=",rank)
            print("제목=",title)
            print("가수=",singer)
            print("총댓글수=",ctotal)
            print("장르=",singty)
            
            time.sleep(random.uniform(2, 4))
            
            
f.close() 

