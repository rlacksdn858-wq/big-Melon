import pymysql
import pandas as pd
class DBManager :
    def DBOpen(self,host,dbname,id,pw) :
        try :
            self.con = pymysql.connect(
                host=host,
                port=3306, 
                user=id, 
                passwd=pw,
                db=dbname, charset ="euckr")
            if self.con != None :
                self.cursor = self.con.cursor()
                return True
            return False
        except :
            return False
    
    def DBClose(self) :
        self.con.close()
        
    
    def RunSQL(self,sql) :
        try :
            print("SQL:" + sql)
            result = self.cursor.execute(sql)
            print("result:" + str(result))
            self.con.commit()
            return True
        except pymysql.err.InternalError as e:
            e, msg = e.args
            print("error:" + msg)
            return False
    
    def OpenQuery(self,sql):
        try :
            self.cursor.execute(sql)
            self.data = self.cursor.fetchall()
            self.num_fields = len(self.cursor.description)
            return True
        except :
            return False       
        
    def CloseQuery(self) :
        self.cursor.close()
        
    def GetTotal(self):
        return len(self.data)
    
    def GetData(self):
        return self.data
    
    def GetValue(self,index,column):
        count = -1
        for name in self.cursor.description:
            count = count + 1
            #print(name[0])
            if name[0] == column :            
                return self.data[index][count]
        return ""
    
    
#df = pd.read_csv("gaon.csv", encoding="euc-kr")

#print(df.iloc[0][5])

"""
db = DBManager()
if db.DBOpen("192.168.0.117", "bigdata", "dteam", "ezen") == False :
    print("Error")
else:    
    print("ok")
"""
"""
    for i in range(1,51):
        title = "%02d 번째 제목입니다." % i
        sql  = "insert into imsi (title) "
        sql += "values ('" + title + "')"
        #sql = "delete from imsi "
        db.RunSQL(sql)
"""
"""
    db.OpenQuery("select * from imsi")
    print(db.GetTotal())
    for row in range(0,5) :
        print(db.GetValue(row,"title"))
    db.CloseQuery()
"""    
    