import MySQL.connector 
def createtable():
	try:
		con = mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='internshipdb')
bj=orc.connect("local host")
		cur=conobj.cursor()
		cur.execute("""create table Banking(Acno int(10) Primary key,CName Varchar(10),Bal int(7),PIN int(4),ADCno int(12), PAN Varchar(10)))"""
		cur.execute('SHOW TABLES')
		for table in cur.fetchall():
			print("Table:", table[0])
		con.commit()		
		print("Table created successfully..verify")
	except mc.Error as e:
		print("Problem in mc",e)