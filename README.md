\# 🍽️ Local Food Wastage Management System



\## Project Overview



The Local Food Wastage Management System is a web application developed using Python, MySQL, and Streamlit. The application helps reduce food wastage by connecting food providers with NGOs and individuals in need.



It allows providers to list surplus food, receivers to claim food, and administrators to analyze food donation trends using SQL and interactive dashboards.



\---



\# Problem Statement



Food wastage is one of the biggest global challenges. Restaurants, supermarkets, and households often discard edible food while many people struggle with food insecurity.



This project provides a platform to redistribute surplus food efficiently and reduce waste.



\---



\# Objectives



\- Reduce food wastage

\- Connect food providers with receivers

\- Store food information using MySQL

\- Perform SQL analysis

\- Visualize food donation trends

\- Provide CRUD functionality

\- Build an interactive Streamlit application



\---



\# Technologies Used



\- Python

\- MySQL

\- SQL

\- Streamlit

\- Pandas

\- Plotly

\- PyMySQL



\---



\# Folder Structure



```

Local\_Food\_Management\_System/



│── data/

│── database/

│── images/

│── notebooks/

│── streamlit\_app/

│     ├── app.py

│     ├── db\_connection.py

│

│── requirements.txt

│── README.md

```



\---



\# Database Tables



1\. Providers

2\. Receivers

3\. Food Listings

4\. Claims



\---



\# Features



\### Home



\- Project Information

\- Live Statistics



\### Dashboard



\- KPI Cards

\- Food Type Distribution

\- Meal Type Distribution

\- Claim Status

\- Food Listings by City

\- Top Providers

\- Top Receivers

\- Monthly Claims

\- Food Expiry Trend



\### Providers



Displays all food providers.



\### Receivers



Displays all receivers.



\### Food Listings



Includes filters for:



\- City

\- Provider

\- Food Type

\- Meal Type



Displays provider contact details.



\### Claims



Displays all food claims.



\### SQL Analysis



Includes 15 SQL queries for data analysis.



\### CRUD Operations



\- Create Food Listing

\- Read Food Listing

\- Update Food Listing

\- Delete Food Listing



\---



\# SQL Queries Implemented



1\. Number of providers in each city

2\. Number of receivers in each city

3\. Provider contributing the most food

4\. Provider contact information

5\. Receivers claiming the most food

6\. Total food quantity

7\. City with highest food listings

8\. Most common food types

9\. Claims for each food item

10\. Provider with highest completed claims

11\. Claim status percentage

12\. Average quantity claimed

13\. Most claimed meal type

14\. Quantity donated by provider

15\. Food expiring soon



\---



\# Dashboard Visualizations



\- KPI Cards

\- Pie Charts

\- Bar Charts

\- Line Charts

\- City-wise Analysis

\- Provider-wise Analysis

\- Monthly Claims



\---



\# Installation



Clone the repository



```bash

git clone <repository-link>

```



Install dependencies



```bash

pip install -r requirements.txt

```



Run the application



```bash

cd streamlit\_app



streamlit run app.py

```



\---



\# Future Enhancements



\- Login System

\- Google Maps Integration

\- Email Notifications

\- SMS Notifications

\- Machine Learning Predictions



\---



\# Author



Suraj Vasimalla



