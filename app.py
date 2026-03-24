#import flask and db SQLite3
from flask import Flask,render_template,request ,redirect,url_for,flash
import re                                       #for creating patterns
import sqlite3
from datetime import datetime

#initialising db and creating the table
conn = sqlite3.connect('database/parking.db')   #initialize db 
cursor_obj = conn.cursor()                      #creating cursor obect and connect to db
query = """ CREATE TABLE IF NOT EXISTS tickets (ID INTEGER PRIMARY KEY AUTOINCREMENT ,
                                                Vehicle_Type TEXT NOT NULL , 
                                                Vehicle_No TEXT NOT NULL , 
                                                Entry_datetime DATETIME NOT NULL , 
                                                Exit_datetime DATETIME, 
                                                amount REAL )"""        #sql query for creating table
cursor_obj.execute(query)                       #executed the table creation query using cursor object
conn.commit()                                   #save changes
conn.close()                                    #close connection

#Initialize web application
app = Flask(__name__)
app.secret_key = "mysecretkey"

#route for home page
@app.route('/')
def index():
    return render_template('index.html')

#route for admin login page
@app.route("/admin_login", methods=["GET","POST"])
def admin_login():

    if request.method == "POST":                                  #accept user input and store it in a variable
        umail = request.form['usermail']
        password = request.form['password']

        if umail=="admin@gmail.com" and password=="admin":        #validate the input 
            return redirect(url_for('admin_view'))

        else:
            flash("Invalid credentials....Try again")
            return redirect(url_for('admin_login'))
    
    return render_template('admin_login.html')


#route for staff login page
@app.route("/staff_login", methods=["GET","POST"])
def staff_login():
    
    if request.method == "POST":                                 #accept user input and store it in a variable
        umail = request.form['usermail']
        password = request.form['password']                      

        if umail=="staff@gmail.com" and password=="staff":       #validate the input
            return redirect(url_for('create_ticket'))

        else:
            flash("Invalid credentials....Try again")
            return redirect(url_for('staff_login'))

    return render_template('staff_login.html')


#route for ticket creation page
@app.route("/create_ticket")
def create_ticket():
    success = request.args.get('success')
    error = request.args.get('error')

    message = None

    if success:
        message = "TICKET GENERATED SUCCESSFULLY...."

    elif error:
        message = "PLEASE FILL ALL REQUIRED FIELDS...!"
    
    return render_template('create_ticket.html' , message = message)

@app.route("/submit", methods=['POST'])                               #storing user input into variables
def submit():
    vehicle_type = request.form.get('vehicle_type')
    vehicle_number = request.form.get('vehicle_number')
    entry_date = request.form.get('entry_date')
    exit_date = request.form.get('exit_date')
    entry_time = request.form.get('entry_time')
    exit_time = request.form.get('exit_time')
    amount = request.form.get("amount")

    entry_datetime = datetime.strptime(f"{entry_date} {entry_time}", "%Y-%m-%d %H:%M")     #formatted entry date and time stored in a variable
    exit_datetime = datetime.strptime(f"{exit_date} {exit_time}", "%Y-%m-%d %H:%M")        #formatted exit date and time stored in a variable

    if exit_datetime < entry_datetime:
        flash("Exit date/time cannot be before entry date/time!", "error")                 #validating input
        return redirect(url_for('create_ticket'))

    pattern = r'^[A-z]{2}[0-9]{2}[A-Z]{2}[0-9]{4}$'                    #set a format vor vehicle number.
    vehicle_number = vehicle_number.strip().upper().replace(" ","")    #formatting input
                                    
    if not re.match(pattern , vehicle_number):                         #validating input
        flash("Invalid vehicle number format . Enter a valid format(Eg: KL02AB0001)",'error')

    elif vehicle_type and vehicle_number and entry_date and entry_time:
        flash('TICKET GENERATED SUCCESSFULLY....' , "success")

    else: 
        flash('PLEASE FILL ALL REQUIRED FIELDS...!' , "error")

    conn = sqlite3.connect('database/parking.db')   #initialize db 
    cursor_obj = conn.cursor()                      #creating cursor obect and connect to db
    query = """ INSERT INTO tickets (Vehicle_Type,              
                                     Vehicle_No,
                                     Entry_datetime,
                                     Exit_datetime,
                                     amount)        
                VALUES (?,?,?,?,?)"""            #sql query for data insertion into the table
    cursor_obj.execute(query,(vehicle_type,
                              vehicle_number,
                              entry_datetime,
                              exit_datetime,
                              amount))               #executed the query using cursor object
    conn.commit()                                    #save changes
    conn.close()                                     #close connection
    
    return redirect(url_for('create_ticket'))


@app.route("/admin")
def admin_view():
    conn = sqlite3.connect('database/parking.db')   #initialize db 
    cursor_obj = conn.cursor()                      #creating cursor obect and connect to db
    query = """ SELECT * FROM tickets"""            #sql query for fetching data
    cursor_obj.execute(query)                       #executed the query using cursor object
    data = cursor_obj.fetchall()                    #storing the fetched data in a variable
    conn.close()                                    #close the connection

    return render_template('admin_view.html' , tickets=data)


@app.route("/delete/<int:id>" , methods=["POST"])
def delete_ticket(id):
    conn = sqlite3.connect('database/parking.db')         #initialize db 
    cursor_obj = conn.cursor()                            #creating cursor obect and connect to db
    query = """ DELETE FROM tickets WHERE ID = ?"""       #sql query for deletion of row using where condition
    cursor_obj.execute(query,(id,))                       #executed the table creation query using cursor object
    conn.commit()                                         #save changes
    conn.close()                                          #close the connection
    
    return redirect("/admin") 



#run the app
if __name__ == "__main__":
    app.run(debug=True)
