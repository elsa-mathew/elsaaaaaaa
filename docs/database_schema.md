PARKING LOT TICKETING SYSTEM

Database used : SQLite3

Database Schema

Database name: parking.db

Table : tickets

    This table stores all vehicle details , entry and exit details for the ticket system.

Schema Definition :

    CREATE TABLE IF NOT EXISTS tickets (ID INTEGER PRIMARY KEY AUTOINCREMENT ,
                                        Vehicle_Type TEXT NOT NULL , 
                                        Vehicle_No TEXT NOT NULL , 
                                        Entry_datetime DATETIME NOT NULL , 
                                        Exit_datetime DATETIME, 
                                        amount REAL );

Columns Description :

    Column Name        Data Type         Description
    ***********        *********         ***********       
        id              INTEGER          Unique ticket ID (Primary Key, Auto Increment)
    vehicle_type         TEXT            Type of vehicle (Car, Bike, Truck, etc.)
   vehicle_number        TEXT            Vehicle registration number
   entry_datetime       DATETIME         Date and time when vehicle entered
   exit_datetime        DATETIME         Date and time when vehicle exited (NULL if not exited)
      amount             REAL            Parking fee calculated 

Example :

id    Vehicle_Type    Vehicle_No    Entry_datetime    Exit_datetime    amount

1     Car             KL07AB1234    2026-03-23 10:30  2026-03-23 12:45 50.00


