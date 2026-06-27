CREATE DATABASE food_management;
USE food_management;
CREATE TABLE Providers(

Provider_ID INT PRIMARY KEY,

Name VARCHAR(100),

Type VARCHAR(50),

Address VARCHAR(255),

City VARCHAR(50),

Contact VARCHAR(20)

);
CREATE TABLE Receivers(

Receiver_ID INT PRIMARY KEY,

Name VARCHAR(100),

Type VARCHAR(50),

City VARCHAR(50),

Contact VARCHAR(20)

);
CREATE TABLE Food_Listings(

Food_ID INT PRIMARY KEY,

Food_Name VARCHAR(100),

Quantity INT,

Expiry_Date DATE,

Provider_ID INT,

Provider_Type VARCHAR(50),

Location VARCHAR(50),

Food_Type VARCHAR(50),

Meal_Type VARCHAR(50),

FOREIGN KEY (Provider_ID)

REFERENCES Providers(Provider_ID)

);
CREATE TABLE Claims(

Claim_ID INT PRIMARY KEY,

Food_ID INT,

Receiver_ID INT,

Status VARCHAR(20),

Timestamp DATETIME,

FOREIGN KEY(Food_ID)

REFERENCES Food_Listings(Food_ID),

FOREIGN KEY(Receiver_ID)

REFERENCES Receivers(Receiver_ID)

);


ALTER TABLE Providers
MODIFY Contact VARCHAR(100);
ALTER TABLE Receivers
MODIFY Contact VARCHAR(100);
SELECT COUNT(*) FROM Providers;

SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE claims;

TRUNCATE TABLE food_listings;

TRUNCATE TABLE receivers;

TRUNCATE TABLE providers;

SET FOREIGN_KEY_CHECKS = 1;

ALTER TABLE providers
MODIFY COLUMN Contact VARCHAR(100);

ALTER TABLE receivers
MODIFY COLUMN Contact VARCHAR(100);

DESCRIBE providers;
DESCRIBE receivers;

SELECT COUNT(*) FROM providers;

SELECT COUNT(*) FROM receivers;

SELECT COUNT(*) FROM food_listings;

SELECT COUNT(*) FROM claims;