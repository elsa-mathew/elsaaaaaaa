USER MANAGEMENT CLI APPLICATION(using python and SQLite3)

-Developer : Elsa Mathew

Description :

    This is a simple web-based Parking Lot Ticketing System developed using Python (Flask) and SQLite3. It provides a role-based system where Admin and Staff can perform different operations through a browser interface.The system allows efficient management of parking records by generating and storing tickets digitally.

* Features include:
Admin Login
Staff Login
Generate Parking Ticket
View Parking Records
Input Validation (Vehicle Number Format)
Store data in database


Technologies Used:

    . Python(Flask)     - Backend Framework
    . HTML , CSS , JS   - Frontend
    . SQLite3           - Database
    . VS code           - Development Environment

Project Structure:

    parking-lot-ticketing-system/
    │
    ├----- app.py
    ├----- requirements.txt
    ├----- README.md
    ├----- database/
    │         └----- parking.db
    ├----- templates/
    │         ├----- index.html
    │         ├----- admin_login.html
    │         ├----- staff_login.html
    │         ├----- create_ticket.html
    │         └----- admin_view.html
    ├----- static/
    │         ├----- css/
    │         │        └----- style.css
    │         └----- images/
    ├----- docs/
    │         ├----- project_overview.md
    │         ├----- database_schema.md
    │         └----- flow_explanation.md
    ├----- screenshots/
    │          ├----- ticket_form.png
    │          ├----- admin_view.png
    │          └----- github_repo.png
    └----- .gitignore

Usecase / How to run the program:

    If you want to run the code you will need to do the following steps:

        . Open terminal in project folder
        . Run the following command : python main.py
        . Open browser and go to: http://127.0.0.1:5000/

IMPORTANT STEPS:

    . Make sure you have installed python (version :3.x ) , VS code for your OS.
    . Install Flask if not installed : pip install flask
    . After you have successfully installed create a project folder (parking-lot-ticketing-system/) in your preferred directory.
    . Open this folder(user-management-cli/) using VS Code.
    . Inside the folder create files (app.py , html pages for templates , css stylesheet) 
    . The backend logic is implented inside app.py using Flask(Python)
    . UI templates are created and styled using HTML and CSS respectively.
    . Then create a db file (parking.db) and a table named (tickets).     [we can create the db file either explicitly or 
                                                                           implicitly through the python script. In  
                                                                           this project i created it implicitly in main.py file.]

    . Database Details:

                    Database Name: parking.db
                    Table Name: tickets
                    Fields:
                        * id (Primary Key)
                        * Vehicle_Type
                        * Vehicle_No
                        * Entry_datetime
                        * Exit_datetime
                        * Amount
    . Now run the program from terminal opened in the project folder using the command : python app.py.

Application Flow :

        Home Page (index.html)
                  ↓
             Select Role
               /     \
           Admin      Staff
             ↓          ↓
       Admin Login   Staff Login
             ↓          ↓
       Admin View    Create Ticket

Project Overview:

    This is a web-based Parking Lot Ticketing System designed to simplify parking management. The system allows staff to generate tickets by entering vehicle details, while admins can view and manage all parking records.

    The project demonstrates core concepts such as:
	    •	Flask routing
	    •	Form handling (GET & POST)
	    •	Database integration using SQLite3
	    •	Role-based access system

    It is ideal for beginners to understand how web applications work with backend logic and databases.