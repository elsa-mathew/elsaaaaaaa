Parking Lot Ticketing System – Flow Explanation

Overview

    This system is a web-based application built using Flask (Python) and HTML/CSS.
    It provides two types of user access:
	•	Admin
	•	Staff

Each user type has a separate workflow and functionality.

Application Flow

1.Home Page (index.html)
	•	This is the entry point of the application.
	•	Users are presented with two options:
	•	Admin Login
	•	Staff Login

Navigation:
	•	Clicking Admin → redirects to /admin_login
	•	Clicking Staff → redirects to /staff_login

2.Admin Login (/admin_login)
	•	Displays login form for admin credentials.
	•	Accepts:
	    *	Email
	    *	Password

Logic:
	•	If credentials are valid:
	    *	Redirect → /admin_view
	•	Else:
	    *	Show error message("Invalid credentials...Try again")


3.Admin Dashboard (/admin_view)
	•	Accessible only after successful admin login.
	•	Admin can:
	    *   View all parking tickets
	    

4.Staff Login (/staff_login)
	•	Displays login form for staff credentials.

Logic:
	•	If credentials are valid:
	    *	Redirect → /create_ticket
	•	Else:
	    *	Show error message("Invalid credentials...Try again")

5.Create Ticket Page (/create_ticket)
	•	Accessible after staff login.
	•	Staff can enter:
	    *	Vehicle Type
	    *	Vehicle Number
	    *	Entry Date & Time
	    *	Exit Date & Time
	    *	Amount

Logic:
	•	On form submission (POST request):
	•	Validate vehicle number format
	•	Validate date and time
	•	Check required fields
	•	Insert data into database (SQLite)

Output:
	•	Success → "Ticket Generated Successfully"
	•	Error → "Please fill all required fields"


Request Flow Summary

                      User → index.html
                             ↓
                         Select Role
                          /     \
                     Admin       Staff
                       ↓           ↓
                 /admin_login  /staff_login
                       ↓           ↓
                 (admin_view)  (create_ticket)