# MusicReply.py 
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
import requests 
from bs4 import BeautifulSoup
import json
import date as mdate
#day = ["20220103", "20220110", "20220117", "20220124", "20220131", "20220207" , "20220214" , "20220221" , "20220228" ,"20220307" ,"20220314" ,"20220321" ,"20220328" ,"20220404", "20220411", "20220418" ,"20220425","20220502", "20220509", "20220516", "20220523", "20220530"]
day = ["20220530"]
#==============================================
#벅스뮤직 댓글 조회
#==============================================
def NewsongId(date):
    csvr = pd.read_csv('D:\JHS\Music\벅스_음악정보.csv',encoding="euc-kr")
    #print(csvr)
    csvr = csvr["음악번호"]
    lcsv = []
    for i in range(0,len(csvr)):    
        lcsv.insert(i,csvr[i])
        cs = GetBugsMusic(str(lcsv[i]))
        no = str(lcsv[i])
        #print("cs:" + cs)
        #print(str(lcsv[i]))
        #CsvSave(no,cs) #csv파일에 저장
    #print(lcsv)
    


def CsvSave(no,total,com):    
    date = "댓글 수=" + no + "\n\n=" + total + "\n\n=" + com
    #print(date) # 들어가는 데이터 확인
    #print("="*30)
    f = open("댓글완결.csv","a", newline="", encoding='utf-8-sig')
    wr = csv.writer(f)
    wr.writerow([no,total,com])
"""
def BugsDate(date):
    url = "https://music.bugs.co.kr/chart/track/week/total?chartdate=" + str(date)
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
        totalComment = GetBugsMusic(a[i]) #댓글 구하는 함수에 코드 리스트를 넣는다
        #print("totalComment:" + totalComment)
        #CsvSave(totalComment) #csv파일에 저장
    #print(a)
"""
def GetBugsMusic(songID):
    groupID = ""
    
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }

    url = "https://music.bugs.co.kr/track/" + songID
    response = requests.get(url,headers=agent_head)
    #print(response.text)
    soap  = BeautifulSoup(response.text, "html.parser")
    items = soap.find_all("span",attrs={"id":"totalComment"})
    #print(items)
    for item in items :
        #print(item)
        if item.has_attr("cmt_disp_comment_count"):
            groupID = item.attrs["cmt_disp_comment_count"]
    if groupID == "" :
        return ""

    replayText = ""
    for page in range(1,1000) :
        print("bugs! page:" + str(page))
        url = "https://music.bugs.co.kr/comment/ajax/list"
        param = ""
        param = param + "area=comment_group&ui=mtype&"
        param = param + "comment_group_id=" + groupID + "&"
        param = param + "content_type=TRACK&"
        param = param + "target_id=" + songID + "&"
        param = param + "page=" + str(page) + "&"
        param = param + "sort_type=regdate&direct_my_comment_id=0"
        param = param + "&direct_comment_reply_id=0&limit_comment_content_min_length=1"
        param = param + "&limit_comment_content_max_length=300&"
        param = param + "limit_reply_content_min_length=1&limit_reply_content_max_length=300&"
        param = param + "limit_oneday_comment=10&limit_oneday_reply=20&"
        param = param + "comment_count=81&total_count=96&"
        param = param + "last_page=5&history_page_min=1&"
        param = param + "history_page_max=1&addPage=1&"
        param = param + "sect=COMMENT&action=LIST&method=POST"
        
        url = url + "?" + param
        response = requests.get(url,headers=agent_head)
        #print(response.text)
        
        soap  = BeautifulSoup(response.text, "lxml")
        items = soap.select("p[name=comment]")
        times = soap.select("time[datetime]")
        count = 0
        for items, times in zip(items, times) :
            #print(mdate.GetDiffTime(times.text.strip()))
            
            replayText = replayText + mdate.GetDiffTime(times.text.strip())
            replayText = replayText + "\n\n"
            
            #print(items.text.strip())
            replayText = replayText + items.text.strip()
            replayText = replayText + "\n=========================\n"
            CsvSave(songID,mdate.GetDiffTime(times.text.strip()),str(items.text.strip()))
            count = count + 1
        if count == 0 : break
            
        
    return replayText
    


for date in day:
    NewsongId(date) #해당 함수에 날짜 입력


