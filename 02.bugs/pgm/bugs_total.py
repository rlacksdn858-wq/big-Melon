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

f = open("벅스.csv", "w", encoding='utf-8-sig', newline='\n' )
f.write("순위출처,음원순위,곡명,가수명,산출날짜,음악번호,댓글갯수\n")
day = ["20220103", "20220110", "20220117", "20220124", "20220131", "20220207" , "20220214" , "20220221" , "20220228" ,"20220307" ,"20220314" ,"20220321" ,"20220328" ,"20220404", "20220411", "20220418" ,"20220425","20220502", "20220509", "20220516", "20220523", "20220530"]
#day = ["20220103"]
###############################################################################

#가져올 그 주 날짜를 받는다
def BugsDate(date):
    url = "https://music.bugs.co.kr/chart/track/week/total?chartdate=" + str(date)
    agent_head = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
    }
    response = requests.get(url,headers=agent_head)    
    soup = bs4.BeautifulSoup(response.text,"html.parser")
    #soup = BeautifulSoup(url.text, 'html.parser')
    rank_lists = soup.select('.list > tbody > tr')
    bugs = "B"
    #content = soup.select("tbody>tr")[0]["trackid"] #코드만 추출
    a = []
    for i, rank_list in zip(range(0,100), rank_lists) :
        ranking = rank_list.select_one('td > div.ranking > strong').text
        m_title = rank_list.select_one('th > .title > a').text
        m_artist = rank_list.select_one('td.left > .artist > a').text
        m_title = "\\'".join(m_title.split(",")) 
        m_artist = "\\'".join(m_artist.split(","))
        content = soup.select("tbody>tr")[i]["trackid"] #코드만 추출
        print("순위출처 : " + bugs)
        print("음원순위 : " + ranking)
        print("곡명 : " + m_title)
        print("가수명 : " + m_artist)
        print("음악번호 : " + content)#음악번호
        print("산출날짜 : " + date)#산출날짜
        #f.write(date + "," + content + ",""\n" )
        
        a.insert(i,content) #코드를 리스트 안에 넣는다.
        GetBugsMusic(a[i])
        print("댓글수:" + str(GetBugsMusic(a[i]) + "\n"+"="*40))
        #f.write(date + "," + content + "," + GetBugsMusic(a[i]) + "," "\n" )  
        f.write(bugs + "," + ranking + "," + m_title + "," + m_artist + "," + date + "," + content + "," + GetBugsMusic(a[i]) + "," "\n")
        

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

    totalComment = ""
    for page in range(1,1000) :
        #print("bugs! page:" + str(page))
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
        items = soap.select("div") 
        count = 0
        for item in items :
            #print(item)
            if item.has_attr("total_count"):
                if totalComment == "" :
                    totalComment = item.attrs["total_count"]        
                    #print("댓글갯수 : " + totalComment)#댓글갯수
                    #f.write("\n" + totalComment +",")
                    count = count + 1
        if count == 0 : break
                    
        
            
        
    return totalComment
    
#f.write("\""+spon +"\"\n")
   
for date in day:
    BugsDate(date) #해당 함수에 날짜 입력
    
f.close()