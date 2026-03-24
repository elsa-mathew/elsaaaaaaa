PARKING LOT TICKETING SYSTEM

Project Overview

•	Introduction :
            The Parking Lot Ticketing System is a simple web-based application developed using Flask(Python), HTML and CSS to manage parking operation efficiently. The system replaces manual ticketing methods with a digital solution , allowing user to generate , store and manage parking records. It provide a structured interface for both admin and staff to perform their respective tasks.

•	Objective : 

            The main objective of this project is to design and develop a system that simplifies parking management. This system aims to automate ticket generation records , reduce manual errors, and maintain a proper record of vehicle entries and exits. It also focuses on providing an easy-to-use interface for staff and an efficient monitoring system for administration.

•	Scope of the Project :

            The scope of this project includes the development of a basic parking management system with role-based access. It allows staff to create parking tickets and store vehicle details in database , while admin can view and manage the records. 

•	System Overview :

            The Parking Lot Ticketing System is a web-based application developed using Python (Flask), HTML, and CSS.The system is designed to manage parking operations efficiently by allowing staff to generate tickets and administrators to monitor and manage parking records.

•	Purpose of the Project :

            The main purpose of this project is to:

                       * Replace manual parking management
                       * Automate ticket generation
                       * Store parking details in a database
                       * Reduce human errors and improve efficiency
•   User Roles :
         
            Admin :
                Logs into the system through the admin login page
                Can view all generated parking tickets
                Responsible for monitoring and managing data
            
            Staff :
                Logs into the system through the staff login page
                Creates parking tickets for vehicles
                Enters vehicle and parking details

•	System Workflow :

            1.User opens the application → Home Page (index.html)
            2.Chooses role:
                    * Admin → redirected to Admin Login
                    * Staff → redirected to Staff Login
            3.After login:
                    * Admin → goes to Admin Dashboard (admin_view)
                    * Staff → goes to Create Ticket Page (create_ticket)
            4.Staff enters vehicle details and submits form
            5.System:
                    * Validates input (e.g., vehicle number format)
                    * Stores data in SQLite database
                    * Displays success or error message


•	Technology Stack :

            * Frontend: HTML, CSS
            * Backend: Python (Flask Framework)
            * Database: SQLite3
            * Tools: VS Code, Web Browser
•	System Architecture :

            The system follows a simple three-layer architecture consisting of the frontend, backend, and database. The frontend is built using HTML and CSS, which provides the user interface. The backend is developed using Flask (Python), which handles routing, business logic, and data processing. The database (SQLite) stores all parking-related information. The user interacts with the frontend, which sends requests to the Flask server, and the server processes the request and communicates with the database to store or retrieve data.

•	Database Overview :

            The system uses an SQLite database to store parking ticket details. A main table (e.g., tickets) is used to store data such as vehicle type, vehicle number, entry date, entry time, exit date, exit time, and amount. The database ensures that all parking records are stored systematically and can be retrieved when needed.
•	Modules Description : 

            The system is divided into different modules for better organization:

                    * Home Module: Displays the main page and allows role selection
                    * Admin Module: Allows admin to view and manage parking records
                    * Staff Module: Allows staff to create parking tickets
                    * Login Module: Handles authentication for admin and staff
                    * Ticket Management Module: Handles ticket creation and storage

•	Input and Output : 

            Input:

                * User login credentials (email and password)
                * Vehicle details (type, number, entry/exit date and time)

            Output:

                * Generated parking ticket
                * Success or error messages
                * Display of stored ticket records (for admin)

•	Limitations :

            * Login system uses hardcoded credentials
            * No session management (users can access pages directly)
            * Limited security features
            * No online payment or automation of billing
            * Basic user interface design

•	Future Enhancements :

            * Implement secure authentication using a database
            * Add session management (login/logout functionality)
            * Automatic parking fee calculation
            * Improve UI with modern design
            * Add reporting and analytics features
            * Enable multi-user and multi-location support

•	Conclusion :

            The Parking Lot Ticketing System provides a simple and effective solution for managing parking operations. It reduces manual work, improves data accuracy, and offers a structured way to handle parking records. The project demonstrates practical implementation of web development concepts using Flask and database integration, and it can be further enhanced with advanced features in the future.