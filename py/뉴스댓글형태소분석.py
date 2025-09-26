import dbmanager_utf8 as ma
import pandas as pd
from konlpy.tag import Okt
from matplotlib import rc
from wordcloud import WordCloud
from collections import Counter
import matplotlib.pyplot as plt

def KorMorph(replayText) :
    #형태소 분석을 시작한다. ========================================
    korOkt = Okt()
    
    #형태소 분석 (모든 품사)
    #words = korOkt.morphs(textAll)
    #print(words)
    
    #형태소 분석 (명사)
    nouns = korOkt.nouns(replayText)
    #print(nouns)
    
    #한글자는 제거 
    for i,v in enumerate(nouns):
        if len(v) < 2:
            nouns.pop(i)
            
    #명사 빈도 계산
    count = Counter(nouns)
    nouns = count.most_common(50)
    #print(nouns)
    #print(type(nouns))
    
    #판다스에서 튜플을 변환
    words = []
    count = []
    for item in nouns :
        words.append(item[0])
        count.append(item[1])
    
    #print(words)    
    #print(count)
    nouns = [words,count]
    #print(nouns)

    df = pd.DataFrame(nouns)
    df = df.transpose()
    df.columns  = [ "단어", "빈도수"]
    #빈도수를 숫자로 변환
    df["빈도수"] = df["빈도수"].astype("int64")
    #print(df)
    
    #단어로 정렬
    df = df.sort_values("단어")
    #print(df)
    return df


db = ma.DBManager()
if db.DBOpen("192.168.0.117", "music", "dteam", "ezen") == False :
    print("Error")
else:    
    print("ok")
sql = ""
sql += "select n_no,n_title,n_note from news "
print(sql)
db.OpenQuery(sql)
list = []
total = db.GetTotal()
#total = 3
for i in range(0,total) :
    n_no = db.GetValue(i, "n_no")
    n_title = db.GetValue(i, "n_title")
    n_note = db.GetValue(i, "n_note")
    n_note = n_title + n_note
    #print(str(y_no) + ":" + y_note)
    item = [ n_no , n_note ]
    list.append(item)

procno = 1
for item in list :
    #print(item)    
    print(str(procno) + "/" + str(total) + "번째 처리중...")
    procno = procno + 1
    n_no   = item[0]
    n_note = item[1]
    kw =  KorMorph(n_note)
    for r in range(0,len(kw)):
        word = kw.iloc[r,0]
        bindo = kw.iloc[r,1]
        #print(word)
        #print(bindo)
        sql = "insert into neword (n_no,o_word,o_rank) values ('" + str(n_no) + "','" + word + "','" + str(bindo) + "') ";
        #print(sql)
        db.RunSQL(sql)
        
    
    
db.DBClose()
    
"""
songid = db.GetData()

count_a = 0
for i in songid:
    print(i[0])
    
    count_a = count_a + 1
    if count_a > 3 : break;
    
    slq = "select y_note from reply where s_id='" + str(i[0]) + "'; "
    db.RunSQL(slq)
    db.OpenQuery(slq)
    note = db.GetData()

    for item in note:
        print(item[0])
        KorMorph(item[0])
    
"""        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        

