import urllib.request
import json
import bs4
import re
import dbmanager_utf8 as ma
import pandas as pd
import requests 


db = ma.DBManager()
if db.DBOpen("192.168.0.117", "music", "dteam", "ezen") == False :
    print("Error")
else:    
    print("ok")
db2 = ma.DBManager()
if db2.DBOpen("192.168.0.117", "music", "dteam", "ezen") == False :
    print("Error")
else:    
    print("ok")

def sendDB(title, note, date, songid):
    if title == '' and note == '' and date == '' : return
    
    title = title.replace("\n", "")
    note = note.replace("\n", "")
    title = title.replace("  ", "")
    note = note.replace("  ", "")
    sql = ""
    sql += "insert into news (m_no, n_title, n_date, n_note) "
    sql += "values ('"+ songid + "','" + title.replace("'","\\'") + "','" + date.replace(" ","") + "','" + note.replace("'","\\'") + "') "
    print(sql)
    print("="*50)
    db2.RunSQL(sql)

def Getnote(link):
    list = []
    response = urllib.request.urlopen(link) #url 값을 받아오기
    html = response.read() #url 값을 읽는다.
    encoding = response.info().get_content_charset() # 한글로 변환
    html = html.decode(encoding)
    data = bs4.BeautifulSoup(html, "html.parser") # html로 
    
    try :
        note = data.select_one(".article_body")
        note = note.text
        
        title = data.find(id="news_title")
        title = title.text
        
        
        date = data.select_one("dl.time > dd")
        date = date.text
        date = date.replace("입력", "")
        date = date[0:11]
            
        list = [title, note, date]
        return list
    except:
        list = ["", "" ,""]
        return list

def GetSearch(singer, title, songid) :
    ser = singer + " " + title
    u = urllib.parse.quote(f"{ser}") #변수를 안에 선언 후 변수를 url에 맞게 인코딩
    for i in range(1,11):
        agent_head = {
            "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
            "accept" : "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
        }
        zum_news = "https://search.zum.com/search.zum?method=news&option=accu&qm=f_typing&rd="+str(i)+"&query="+u
        print("검색 주소값 : " + zum_news)
        #print(response.text)
        response = urllib.request.urlopen(zum_news) #url 값을 받아오기
        html = response.read() #url 값을 읽는다.
        encoding = response.info().get_content_charset() # 한글로 변환
        html = html.decode(encoding)
        mydata = bs4.BeautifulSoup(html, "html.parser") # html로 파싱
        res = mydata.select(".type_01 > ul > li") # 클래스명으로 불러온 값을 str로 변환
        res2 = mydata.select("a.report-link") # 클래스명으로 불러온 값을 str로 변환
        for item in res:
            try :
                link = item.select_one("a.report-link").get('href')
                note = Getnote(link)
                if(note != None):
                    #print(note[0])
                    #print(note[1])
                    #print(note[2])
                    #print("="*50)
                    sendDB(note[0],note[1],note[2], str(songid))
                else:
                    continue
            except :
                continue

    

sql = "select m_no,m_title,m_singer from music "
db.RunSQL(sql)
db.OpenQuery(sql)
total = db.GetTotal()

for i in range(0,total):
    songid = db.GetValue(i, "m_no")
    title = db.GetValue(i, "m_title")
    singer = db.GetValue(i, "m_singer")
    setno = singer.find('(')
    if(setno!=-1):
        singer = singer[0:setno]
    GetSearch(singer, title, songid)
    print("가수 : " + singer, "제목 : " + title)
    print("="*50)

