import urllib.request
import json
import bs4
import pandas as pd
import requests 
import re
import requests 
from bs4 import BeautifulSoup
import json
import csv


f = open("meloncomment.csv", "w")
f.write("댓글수\n")
###############################################################################

#가져올 그 주 날짜를 받는다
day = ["20220103&endDay=20220109", "20220110&endDay=20220116","20220117&endDay=20220123", "20220124&endDay=20220130", "20220131&endDay=20220206","20220207&endDay=202202013" ,"20220214&endDay=20220220" , "20220221&endDay=20220227"  , "20220228&endDay=20220306"  ,"20220307&endDay=20220313" ,"20220314&endDay=20220320","20220321&endDay=20220327" ,"20220328&endDay=20220403" ,"20220404&endDay=20220410","20220411&endDay=20220417","20220418&endDay=20220424","20220425&endDay=20220501","20220502&endDay=20220508","20220509&endDay=20220515","20220516&endDay=20220522","20220523&endDay=20220529"]
#day = ["20220103&endDay=20220109"]

agent_head = {
    "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
    "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
}

songList = []
for item in day:
    for page in range(1,3):
        url = "https://www.melon.com/chart/week/index.htm?classCd=GN0000&moved=Y&startDay="+str(item)
        
        response = requests.get(url,headers=agent_head)
        #print(response.text)
        
        #print(response.text)
        soap  = BeautifulSoup(response.text, "html.parser")
        items = soap.select('table > tbody > tr')        
        
        for tr in items :
            #print(tr)
            #print("="* 40)
            #f.write(td[0].text + "," + title + "," + singer + "\n")
            
            songid = ""
            if tr.has_attr("data-song-no"):
                   songid = tr.attrs["data-song-no"]        
                   songList.append(songid)

            #print(songid)
            #print("=" * 40)
        
#print(songList)

for songid in songList :
     url = "https://www.melon.com/song/songReviewCnt.json?songId=" + songid
     #print(url)
     response = requests.get(url,headers=agent_head)
     #print(response.text)
     #print("=" * 80)
     json_data = json.loads(response.text)
     cmt_total = json_data["reviewValidCmtCnt"]
     print(cmt_total)
     
     total = str(cmt_total)
     
     f.write(total +" \n")
      

            
f.close()

###############################################################################    
"""
def GetMelon(songID):
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    

    
    for page in range(1,1000) :
        #print("melon page:" + str(page))
        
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
        json_data = json.loads(response.text)
        #print(json_data)
        list = json_data["result"]["pageInfo"]["validCnt"]
        total = str(list)
    
    

        print(list)
"""
#for date in day:
    #GetMelon("date")
#GetMelon("34997078")
