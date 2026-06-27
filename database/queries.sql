USE food_management;
SELECT City,

COUNT(*) AS Providers

FROM Providers

GROUP BY City;

SELECT City,

COUNT(*) AS Receivers

FROM Receivers

GROUP BY City;

SELECT Provider_Type,

SUM(Quantity)

FROM Food_Listings

GROUP BY Provider_Type;

SELECT *

FROM Providers

WHERE City='New Jessica';

SELECT Receiver_ID,

COUNT(*) Total_Claims

FROM Claims

GROUP BY Receiver_ID

ORDER BY Total_Claims DESC;

SELECT

SUM(Quantity)

FROM Food_Listings;

SELECT

Location,

COUNT(*)

FROM Food_Listings

GROUP BY Location

ORDER BY COUNT(*) DESC;

SELECT

Food_Type,

COUNT(*)

FROM Food_Listings

GROUP BY Food_Type;

SELECT

Food_ID,

COUNT(*)

FROM Claims

GROUP BY Food_ID;

SELECT

Provider_ID,

COUNT(*)

FROM Food_Listings

GROUP BY Provider_ID

ORDER BY COUNT(*) DESC;

SELECT

Status,

COUNT(*)

FROM Claims

GROUP BY Status;

SELECT

Receiver_ID,

AVG(Quantity)

FROM Food_Listings

GROUP BY Receiver_ID;

SELECT

Meal_Type,

COUNT(*)

FROM Food_Listings

GROUP BY Meal_Type;

SELECT

Provider_ID,

SUM(Quantity)

FROM Food_Listings

GROUP BY Provider_ID;

SELECT *

FROM Food_Listings

WHERE Expiry_Date<CURDATE();

SELECT
    c.Receiver_ID,
    AVG(f.Quantity) AS Average_Quantity_Claimed
FROM Claims c
JOIN Food_Listings f
ON c.Food_ID = f.Food_ID
GROUP BY c.Receiver_ID
ORDER BY Average_Quantity_Claimed DESC;