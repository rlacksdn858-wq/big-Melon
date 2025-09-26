import requests
from bs4 import BeautifulSoup
import datetime as dt

f = open("..\\data\\genie.csv", "w")
f.write("출처,날짜, 순위, 노래제목, 가수명\n")

day = ["20220103", "20220110", "20220117", "20220124", "20220131", "20220207" , "20220214" , "20220221" , "20220228" ,"20220307" ,"20220314" ,"20220321" ,"20220328" ,"20220404", "20220411", "20220418", "20220425", "20220502", "20220509", "20220516", "20220523", "20220530"]

for item in day:
    
    for page in range(1,3):
        headers = {'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)AppleWebKit/537.36 (KHTML, like Gecko) Chrome/73.0.3683.86 Safari/537.36'}
        data = requests.get('https://www.genie.co.kr/chart/top200?ditc=W&rtm=N&ymd='+item+'&hh=23&rtm=N&pg='+str(page),headers=headers)
        
        soup = BeautifulSoup(data.text, 'html.parser')
        
        
        trs = soup.select('#body-content > div.newest-list > div > table > tbody > tr')
    
        for tr in trs:
            rank = tr.select_one('td.number').text[0:3].strip()
            title = tr.select_one('td.info > a.title.ellipsis').text.strip()
            if "19금" in title:
                title = title.strip("19금")
                title = title.strip()
                
            artist = tr.select_one('td.info > a.artist.ellipsis').text
            
            title = title.replace(",","")
            
            print( item,rank, title, artist)
            f.write( 'G,' + item + ","+ rank+ "," + title + "," + artist +" \n")
            

f.close()