import pymysql
try:
    #conn=pymysql.connect(host='localhost',port=3306,user='root',passwd='bda123',db='bda2026')
    conn=pymysql.connect(host='localhost',port=3306,user='root',password='admin',database='bda2026')
    if conn!=None:
        print("connected")
    else:
        print("could not connect!!")
except Exception as e:
    print(e)

try:
    cur=conn.cursor()
    ### display all
    cur.execute("select * from dept")
    for row in cur.fetchall():
        print(row)
        # print(row[0],row[1],row[2])
    
    ### display based on condition
    cur.execute("select * from dept where deptno=%s",(10))
    if cur!=None:
        row=cur.fetchone()
        print(row)
    
    ### insert value
    cur.execute("insert into dept values(%s,%s,%s)",(50,"Admin","New York"))
    conn.commit() 


    ### update value
    cur.execute("update dept set dname=%s where deptno=%s",("Media",50))
    conn.commit()


    ## delete value
    cur.execute("delete from dept where deptno=%s",(50))
    conn.commit()


except Exception as e:
    print(e)
finally:
    cur.close()
    conn.close()