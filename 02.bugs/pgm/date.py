from datetime import datetime, timedelta
import time


#value 예시 : "1주전", "1일전", "4일전"
def GetDiffTime(value):
    now = datetime.now()
    before_one_day = now
    #print("현재 :" , now)
    
    value = value.replace(" ","")    
    value = value.replace("전","")
    if value.find("주") > 0 :
        #주단위 계산
        value = value.replace("주","")
        before_one_day = now - timedelta(weeks=int(value))
        #print("주 전 :", before_one_day)   
    elif value.find("시") > 0 :
        before_one_day = now
    elif value.find("일") > 0 :
        #일단위 계산        
        value = value.replace("일","")
        before_one_day = now - timedelta(days=int(value))
        #print("일 전 :", before_one_day)
    elif value.find("월") > 0 :
        #월단위 계산
        value = value.replace("월","")
        before_one_day = now - timedelta(weeks=int(value) * 4)
        #print("월 전 :", before_one_day)   
    elif value :
        before_one_day = datetime.strptime(value, "%Y.%m.%d")
        
    return str(before_one_day)[0:10]

#value 예시 : "2022.01.03"
def GetWeekTime(value):
    now = datetime.strptime(value, "%Y-%m-%d")
    next_one_day = now
    #print("현재 :" , now)
    
    before_one_day = now + timedelta(weeks=1)
        
    return str(before_one_day)[0:10]

#print(GetDiffTime("2011.05.27"))

"""
start = "2012-02-17"
for i in range(1,10):
    start = GetWeekTime(start)
    #print(start)
    #start = GetNextDay(start)
    
"""        
    