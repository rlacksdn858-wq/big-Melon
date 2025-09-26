import dbmanager as ma
import pandas as pd

"""
CSV 파일을 불러와 데이터프레임을 반환해주는 함수
"""
def OpenCSV():
    df = pd.read_csv("../data/지니_댓글정보.csv",encoding="cp949")
    return df

"""
데이터프레임 값을 받아 반복하여 DB에 값을 저장하는 함수
노래 DB
"""
def sandDB(item):
    db = ma.DBManager()
    if db.DBOpen("192.168.0.117", "music", "dteam", "ezen") == False :
        print("Error")
    else:    
        print("ok")
    for i in range(0,len(item)):
        #print(item.iloc[i][3].replace("'","\\'"))
        sql = ""
        sql += "insert into solrank "
        """
        지니, 멜론 값 
        """
        #sql += "(s_ref, s_id, s_title, s_singer, s_kind, s_date, s_rank, s_count) "
        #sql += "values ('" + str(item.iloc[i][0]) + "','" + str(item.iloc[i][1]) + "','" + str(item.iloc[i][2].replace("'","\\'")) + "','" + str(item.iloc[i][3].replace("'","\\'")) + "','" + str(item.iloc[i][4]) + "','" + str(item.iloc[i][5]) + "','" + str(item.iloc[i][6]) + "','" + str(item.iloc[i][7]) + "') "    
        """
        벅스뮤직값
        """
        sql += "(s_ref, s_id, s_title, s_singer, s_date, s_rank, s_count) "
        sql += "values ('" + str(item.iloc[i][0]) + "','" + str(item.iloc[i][1]) + "','" + str(item.iloc[i][2].replace("'","\\'")) + "','" + str(item.iloc[i][3].replace("'","\\'")) + "','" + str(item.iloc[i][4]) + "','" + str(item.iloc[i][5]) + "','" + str(item.iloc[i][6]) + "') "    
        print(sql)
        db.RunSQL(sql)
    db.DBClose()
    
"""
데이터프레임 값을 받아 반복하여 DB에 값을 저장함.
댓글 DB
"""
def getcom(item):
    db = ma.DBManager()
    if db.DBOpen("192.168.0.117", "music", "dteam", "ezen") == False :
        print("Error")
    else:    
        print("ok")
    for i in range(0,len(item)):
        # y_ref는 출처값을 직접 입력함 / G: 지니, B : 벅스, M : 멜론
        y_ref = "G"
        sql = ""
        sql += "insert into reply "
        sql += "(s_id, y_ref, y_date, y_note)"
        sql += "values ('" + str(item.iloc[i][0]) + "','" + y_ref + "','" + str(item.iloc[i][1]) + "','" + str(item.iloc[i][2].replace("'","\\'")) + "') "
        print(sql)
        db.RunSQL(sql)
    db.DBClose()
item = OpenCSV()
#print(item)
#sandDB(item)
getcom(item)
#print(len(item))
#print(item.iloc[0])