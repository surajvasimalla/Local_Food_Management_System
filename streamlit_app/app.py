import streamlit as st
import plotly.express as px

from db_connection import run_query, get_connection

st.set_page_config(
    page_title="Food Management",
    page_icon="🍽️",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Home",
        "Dashboard",
        "Providers",
        "Receivers",
        "Food Listings",
        "Claims",
        "SQL Analysis",
        "CRUD"
    ]
)

if page == "Home":

    st.title("🍽️ Local Food Wastage Management System")

    st.markdown("""
    ## Welcome

    The **Local Food Wastage Management System** is a platform developed to
    reduce food wastage by connecting restaurants, supermarkets, grocery
    stores and individuals with NGOs and people in need.

    The system stores food donation details in a MySQL database and provides
    data analysis using SQL and interactive visualizations using Streamlit.
    """)

    st.markdown("---")

    # ==========================
    # PROJECT OVERVIEW
    # ==========================

    st.header("📌 Project Overview")

    st.write("""
    Food wastage is one of the major global challenges. Every day,
    restaurants and households throw away edible food while many people
    struggle to find enough food.

    This application helps redistribute surplus food by allowing providers
    to list available food and enabling receivers to claim it before it
    expires.
    """)

    st.markdown("---")

    # ==========================
    # TECHNOLOGIES
    # ==========================

    st.header("🛠 Technologies Used")

    col1, col2 = st.columns(2)

    with col1:

        st.success("✔ Python")

        st.success("✔ Streamlit")

        st.success("✔ Pandas")

        st.success("✔ Plotly")

    with col2:

        st.success("✔ MySQL")

        st.success("✔ SQL")

        st.success("✔ Data Analysis")

        st.success("✔ CRUD Operations")

    st.markdown("---")

    # ==========================
    # PROJECT FEATURES
    # ==========================

    st.header("✨ Features")

    st.write("""
    ✔ View Food Providers

    ✔ View Receivers

    ✔ View Food Listings

    ✔ Filter Food by

    • City

    • Food Type

    • Meal Type

    • Provider

    ✔ Contact Providers

    ✔ SQL Analysis

    ✔ CRUD Operations

    ✔ Interactive Dashboard

    ✔ Data Visualization
    """)

    st.markdown("---")

    # ==========================
    # LIVE PROJECT STATISTICS
    # ==========================

    st.header("📈 Live Statistics")

    providers = run_query("""
    SELECT COUNT(*) AS Total
    FROM providers;
    """)

    receivers = run_query("""
    SELECT COUNT(*) AS Total
    FROM receivers;
    """)

    foods = run_query("""
    SELECT COUNT(*) AS Total
    FROM food_listings;
    """)

    claims = run_query("""
    SELECT COUNT(*) AS Total
    FROM claims;
    """)

    quantity = run_query("""
    SELECT IFNULL(SUM(Quantity),0) AS Total
    FROM food_listings;
    """)

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Providers",
        int(providers.iloc[0]["Total"])
    )

    c2.metric(
        "Receivers",
        int(receivers.iloc[0]["Total"])
    )

    c3.metric(
        "Food Listings",
        int(foods.iloc[0]["Total"])
    )

    c4.metric(
        "Claims",
        int(claims.iloc[0]["Total"])
    )

    c5.metric(
        "Food Quantity",
        int(quantity.iloc[0]["Total"])
    )

    st.markdown("---")

    # ==========================
    # QUICK INSIGHTS
    # ==========================

    st.header("📊 Quick Insights")

    city = run_query("""
    SELECT
        Location,
        COUNT(*) AS Total
    FROM food_listings
    GROUP BY Location
    ORDER BY Total DESC
    LIMIT 5;
    """)

    st.dataframe(city, use_container_width=True)

    st.markdown("---")

    # ==========================
    # OPTIONAL IMAGE
    # ==========================

    # Create an "images" folder in your project
    # Place a file named "food.jpg" inside it.

    # Uncomment after adding image

    # st.image(
    #     "images/food.jpg",
    #     use_container_width=True
    # )

    st.markdown("---")

    st.success("✅ Local Food Wastage Management System Developed Using Python, MySQL and Streamlit")

    st.caption("Project developed for Food Wastage Reduction and Data Analysis")
elif page == "Dashboard":

    st.title("📊 Dashboard")
    st.markdown("## Local Food Wastage Management Dashboard")

    # ==========================
    # KPI CARDS
    # ==========================

    providers = run_query("SELECT COUNT(*) AS Total FROM providers")
    receivers = run_query("SELECT COUNT(*) AS Total FROM receivers")
    foods = run_query("SELECT COUNT(*) AS Total FROM food_listings")
    claims = run_query("SELECT COUNT(*) AS Total FROM claims")
    quantity = run_query("SELECT IFNULL(SUM(Quantity),0) AS Total FROM food_listings")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Providers", int(providers.iloc[0]["Total"]))
    c2.metric("Receivers", int(receivers.iloc[0]["Total"]))
    c3.metric("Food Listings", int(foods.iloc[0]["Total"]))
    c4.metric("Claims", int(claims.iloc[0]["Total"]))
    c5.metric("Food Quantity", int(quantity.iloc[0]["Total"]))

    st.markdown("---")

    # ======================================================
    # ROW 1
    # ======================================================

    col1, col2 = st.columns(2)

    with col1:

        df = run_query("""
        SELECT
            Food_Type,
            COUNT(*) AS Total
        FROM food_listings
        GROUP BY Food_Type;
        """)

        fig = px.pie(
            df,
            names="Food_Type",
            values="Total",
            title="Food Type Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        df = run_query("""
        SELECT
            Meal_Type,
            COUNT(*) AS Total
        FROM food_listings
        GROUP BY Meal_Type;
        """)

        fig = px.bar(
            df,
            x="Meal_Type",
            y="Total",
            title="Meal Type Distribution",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ======================================================
    # ROW 2
    # ======================================================

    col3, col4 = st.columns(2)

    with col3:

        df = run_query("""
        SELECT
            Status,
            COUNT(*) AS Total
        FROM claims
        GROUP BY Status;
        """)

        fig = px.pie(
            df,
            names="Status",
            values="Total",
            title="Claim Status"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:

        df = run_query("""
        SELECT
            Location,
            COUNT(*) AS Total
        FROM food_listings
        GROUP BY Location
        ORDER BY Total DESC;
        """)

        fig = px.bar(
            df,
            x="Location",
            y="Total",
            title="Food Listings by City",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ======================================================
    # ROW 3
    # ======================================================

    col5, col6 = st.columns(2)

    with col5:

        df = run_query("""
        SELECT
            Provider_Type,
            SUM(Quantity) AS Total
        FROM food_listings
        GROUP BY Provider_Type;
        """)

        fig = px.bar(
            df,
            x="Provider_Type",
            y="Total",
            title="Food Quantity by Provider Type",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    with col6:

        df = run_query("""
        SELECT
            p.Name,
            SUM(f.Quantity) AS Total
        FROM providers p
        JOIN food_listings f
        ON p.Provider_ID=f.Provider_ID
        GROUP BY p.Name
        ORDER BY Total DESC
        LIMIT 10;
        """)

        fig = px.bar(
            df,
            x="Name",
            y="Total",
            title="Top 10 Food Providers",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ======================================================
    # ROW 4
    # ======================================================

    col7, col8 = st.columns(2)

    with col7:

        df = run_query("""
        SELECT
            r.Name,
            COUNT(c.Claim_ID) AS Total
        FROM receivers r
        JOIN claims c
        ON r.Receiver_ID=c.Receiver_ID
        GROUP BY r.Name
        ORDER BY Total DESC
        LIMIT 10;
        """)

        fig = px.bar(
            df,
            x="Name",
            y="Total",
            title="Top 10 Receivers",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    with col8:

        df = run_query("""
        SELECT
            Expiry_Date,
            COUNT(*) AS Total
        FROM food_listings
        GROUP BY Expiry_Date
        ORDER BY Expiry_Date;
        """)

        fig = px.line(
            df,
            x="Expiry_Date",
            y="Total",
            markers=True,
            title="Food Expiry Trend"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ======================================================
    # ROW 5
    # ======================================================

    col9, col10 = st.columns(2)

    with col9:

        df = run_query("""
        SELECT
            Location,
            SUM(Quantity) AS Total
        FROM food_listings
        GROUP BY Location
        ORDER BY Total DESC;
        """)

        fig = px.bar(
            df,
            x="Location",
            y="Total",
            title="Food Quantity by City",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    with col10:

        df = run_query("""
        SELECT
            DATE_FORMAT(Timestamp,'%Y-%m') AS Month,
            COUNT(*) AS Total
        FROM claims
        GROUP BY Month
        ORDER BY Month;
        """)

        fig = px.line(
            df,
            x="Month",
            y="Total",
            markers=True,
            title="Monthly Claims"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ======================================================
    # ROW 6
    # ======================================================

    col11, col12 = st.columns(2)

    with col11:

        df = run_query("""
        SELECT
            Food_Name,
            Quantity
        FROM food_listings
        ORDER BY Quantity DESC
        LIMIT 10;
        """)

        fig = px.bar(
            df,
            x="Food_Name",
            y="Quantity",
            title="Top 10 Foods by Quantity",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    with col12:

        df = run_query("""
        SELECT
            City,
            COUNT(*) AS Providers
        FROM providers
        GROUP BY City
        ORDER BY Providers DESC;
        """)

        fig = px.bar(
            df,
            x="City",
            y="Providers",
            title="Providers by City",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

elif page == "Providers":

    st.title("🏢 Providers")

    query = "SELECT * FROM providers;"
    df = run_query(query)

    st.dataframe(df)

elif page == "Receivers":

    st.title("🙋 Receivers")

    query = "SELECT * FROM receivers;"
    df = run_query(query)

    st.dataframe(df)

elif page == "Food Listings":

    st.title("🍛 Food Listings")

    query = """
    SELECT
        f.*,
        p.Name AS Provider_Name,
        p.Contact,
        p.Address
    FROM food_listings f
    JOIN providers p
    ON f.Provider_ID = p.Provider_ID;
    """

    df = run_query(query)

    # ---------------- Filters ----------------

    city = st.selectbox(
        "Select City",
        ["All"] + sorted(df["Location"].unique().tolist())
    )

    food_type = st.selectbox(
        "Food Type",
        ["All"] + sorted(df["Food_Type"].unique().tolist())
    )

    meal_type = st.selectbox(
        "Meal Type",
        ["All"] + sorted(df["Meal_Type"].unique().tolist())
    )

    provider = st.selectbox(
        "Provider",
        ["All"] + sorted(df["Provider_Name"].unique().tolist())
    )

    # ---------------- Filtering ----------------

    filtered = df.copy()

    if city != "All":
        filtered = filtered[filtered["Location"] == city]

    if food_type != "All":
        filtered = filtered[filtered["Food_Type"] == food_type]

    if meal_type != "All":
        filtered = filtered[filtered["Meal_Type"] == meal_type]

    if provider != "All":
        filtered = filtered[filtered["Provider_Name"] == provider]

    st.dataframe(filtered)

    st.write("### Contact Details")

    st.dataframe(
        filtered[
            [
                "Provider_Name",
                "Contact",
                "Address"
            ]
        ].drop_duplicates()
    )

elif page == "Claims":

    st.title("📋 Claims")

    query = """
    SELECT
        c.Claim_ID,
        f.Food_Name,
        r.Name AS Receiver_Name,
        c.Status,
        c.Timestamp
    FROM claims c
    JOIN food_listings f
        ON c.Food_ID = f.Food_ID
    JOIN receivers r
        ON c.Receiver_ID = r.Receiver_ID
    ORDER BY c.Timestamp DESC;
    """

    df = run_query(query)

    st.dataframe(df, use_container_width=True)

elif page == "SQL Analysis":

    st.title("📊 SQL Analysis")

    queries = {

        "1. Number of Food Providers in Each City":
        """
        SELECT City, COUNT(*) AS Total_Providers
        FROM providers
        GROUP BY City
        ORDER BY Total_Providers DESC;
        """,

        "2. Number of Receivers in Each City":
        """
        SELECT City, COUNT(*) AS Total_Receivers
        FROM receivers
        GROUP BY City
        ORDER BY Total_Receivers DESC;
        """,

        "3. Provider Type Contributing the Most Food":
        """
        SELECT Provider_Type,
               SUM(Quantity) AS Total_Food_Donated
        FROM food_listings
        GROUP BY Provider_Type
        ORDER BY Total_Food_Donated DESC;
        """,

        "4. Contact Information of Providers":
        """
        SELECT Name,
               City,
               Contact
        FROM providers
        ORDER BY City;
        """,

        "5. Receivers Who Claimed the Most Food":
        """
        SELECT
            r.Receiver_ID,
            r.Name,
            COUNT(c.Claim_ID) AS Total_Claims
        FROM claims c
        JOIN receivers r
            ON c.Receiver_ID = r.Receiver_ID
        GROUP BY r.Receiver_ID, r.Name
        ORDER BY Total_Claims DESC;
        """,

        "6. Total Quantity of Food Available":
        """
        SELECT
            SUM(Quantity) AS Total_Food_Quantity
        FROM food_listings;
        """,

        "7. City with Highest Number of Food Listings":
        """
        SELECT
            Location,
            COUNT(*) AS Total_Listings
        FROM food_listings
        GROUP BY Location
        ORDER BY Total_Listings DESC;
        """,

        "8. Most Common Food Types":
        """
        SELECT
            Food_Type,
            COUNT(*) AS Total
        FROM food_listings
        GROUP BY Food_Type
        ORDER BY Total DESC;
        """,

        "9. Number of Claims for Each Food Item":
        """
        SELECT
            f.Food_Name,
            COUNT(c.Claim_ID) AS Total_Claims
        FROM claims c
        JOIN food_listings f
            ON c.Food_ID = f.Food_ID
        GROUP BY f.Food_Name
        ORDER BY Total_Claims DESC;
        """,

        "10. Provider with Highest Successful Claims":
        """
        SELECT
            p.Name,
            COUNT(c.Claim_ID) AS Successful_Claims
        FROM claims c
        JOIN food_listings f
            ON c.Food_ID = f.Food_ID
        JOIN providers p
            ON f.Provider_ID = p.Provider_ID
        WHERE c.Status = 'Completed'
        GROUP BY p.Name
        ORDER BY Successful_Claims DESC;
        """,

        "11. Claim Status Percentage":
        """
        SELECT
            Status,
            COUNT(*) AS Total_Claims,
            ROUND(
                COUNT(*) * 100 /
                (SELECT COUNT(*) FROM claims),
                2
            ) AS Percentage
        FROM claims
        GROUP BY Status;
        """,

        "12. Average Quantity Claimed Per Receiver":
        """
        SELECT
            r.Name,
            AVG(f.Quantity) AS Average_Quantity
        FROM claims c
        JOIN receivers r
            ON c.Receiver_ID = r.Receiver_ID
        JOIN food_listings f
            ON c.Food_ID = f.Food_ID
        GROUP BY r.Name
        ORDER BY Average_Quantity DESC;
        """,

        "13. Most Claimed Meal Type":
        """
        SELECT
            f.Meal_Type,
            COUNT(c.Claim_ID) AS Total_Claims
        FROM claims c
        JOIN food_listings f
            ON c.Food_ID = f.Food_ID
        GROUP BY f.Meal_Type
        ORDER BY Total_Claims DESC;
        """,

        "14. Total Quantity Donated by Each Provider":
        """
        SELECT
            p.Name,
            SUM(f.Quantity) AS Total_Donated
        FROM providers p
        JOIN food_listings f
            ON p.Provider_ID = f.Provider_ID
        GROUP BY p.Name
        ORDER BY Total_Donated DESC;
        """,

        "15. Food Listings Expiring Soon":
        """
        SELECT
            Food_Name,
            Quantity,
            Expiry_Date,
            Location
        FROM food_listings
        WHERE Expiry_Date <= DATE_ADD(CURDATE(), INTERVAL 3 DAY)
        ORDER BY Expiry_Date;
        """
    }

    selected_query = st.selectbox(
        "Select a Query",
        list(queries.keys())
    )

    st.subheader(selected_query)

    result = run_query(queries[selected_query])

    st.dataframe(result, use_container_width=True)

elif page == "CRUD":

    st.title("✏️ CRUD Operations")

    conn = get_connection()
    cursor = conn.cursor()

    operation = st.selectbox(
        "Select Operation",
        [
            "View Food Listings",
            "Add Food Listing",
            "Update Food Listing",
            "Delete Food Listing"
        ]
    )

    # ==========================================================
    # VIEW
    # ==========================================================

    if operation == "View Food Listings":

        df = run_query("""
        SELECT
            Food_ID,
            Food_Name,
            Quantity,
            Expiry_Date,
            Provider_ID,
            Provider_Type,
            Location,
            Food_Type,
            Meal_Type
        FROM food_listings
        ORDER BY Food_ID;
        """)

        st.dataframe(df, use_container_width=True)

    # ==========================================================
    # ADD
    # ==========================================================

    elif operation == "Add Food Listing":

        st.subheader("➕ Add New Food Listing")

        food_name = st.text_input("Food Name")

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        expiry_date = st.date_input("Expiry Date")

        provider_id = st.number_input(
            "Provider ID",
            min_value=1,
            step=1
        )

        provider_type = st.selectbox(
            "Provider Type",
            [
                "Restaurant",
                "Supermarket",
                "Grocery Store",
                "Bakery",
                "Individual"
            ]
        )

        location = st.text_input("Location")

        food_type = st.selectbox(
            "Food Type",
            [
                "Vegetarian",
                "Non-Vegetarian",
                "Vegan"
            ]
        )

        meal_type = st.selectbox(
            "Meal Type",
            [
                "Breakfast",
                "Lunch",
                "Dinner",
                "Snacks"
            ]
        )

        if st.button("Add Food"):

            cursor.execute(
                """
                INSERT INTO food_listings
                (
                    Food_Name,
                    Quantity,
                    Expiry_Date,
                    Provider_ID,
                    Provider_Type,
                    Location,
                    Food_Type,
                    Meal_Type
                )

                VALUES
                (%s,%s,%s,%s,%s,%s,%s,%s)
                """,
                (
                    food_name,
                    quantity,
                    expiry_date,
                    provider_id,
                    provider_type,
                    location,
                    food_type,
                    meal_type
                )
            )

            conn.commit()

            st.success("✅ Food Listing Added Successfully")

    # ==========================================================
    # UPDATE
    # ==========================================================

    elif operation == "Update Food Listing":

        st.subheader("✏ Update Food Listing")

        food_id = st.number_input(
            "Enter Food ID",
            min_value=1,
            step=1
        )

        new_food_name = st.text_input("New Food Name")

        new_quantity = st.number_input(
            "New Quantity",
            min_value=1,
            step=1
        )

        new_expiry = st.date_input("New Expiry Date")

        new_location = st.text_input("New Location")

        if st.button("Update Food"):

            cursor.execute(
                """
                UPDATE food_listings

                SET
                    Food_Name=%s,
                    Quantity=%s,
                    Expiry_Date=%s,
                    Location=%s

                WHERE Food_ID=%s
                """,
                (
                    new_food_name,
                    new_quantity,
                    new_expiry,
                    new_location,
                    food_id
                )
            )

            conn.commit()

            st.success("✅ Food Listing Updated Successfully")

    # ==========================================================
    # DELETE
    # ==========================================================

    elif operation == "Delete Food Listing":

        st.subheader("🗑 Delete Food Listing")

        food_id = st.number_input(
            "Enter Food ID",
            min_value=1,
            step=1
        )

        st.warning("This action cannot be undone.")

        confirm = st.checkbox("I confirm that I want to delete this record.")

        if st.button("Delete Food"):

            if confirm:

                cursor.execute(
                    """
                    DELETE
                    FROM food_listings
                    WHERE Food_ID=%s
                    """,
                    (food_id,)
                )

                conn.commit()

                st.success("✅ Food Listing Deleted Successfully")

            else:

                st.error("Please confirm before deleting.")

    conn.close()