import streamlit as st
import pandas as pd
import plotly.express as px
from database import create_tables, get_connection

create_tables()

st.set_page_config(
    page_title="BuildPro | Civil Engineering",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CSS
# =========================================================

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: white;
}

.hero {
    padding: 32px;
    border-radius: 20px;
    background: linear-gradient(135deg, #172554, #1d4ed8);
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    margin: 0;
}

.hero p {
    font-size: 17px;
    opacity: 0.9;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.07);
    border: 1px solid #e5e7eb;
}

.metric-title {
    color: #64748b;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #172554;
    font-size: 28px;
    font-weight: 700;
}

.section-title {
    color: #172554;
    font-size: 24px;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 15px;
}

.info-box {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border-left: 5px solid #1d4ed8;
    box-shadow: 0 3px 12px rgba(0,0,0,0.06);
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("# 🏗️ BuildPro")
    st.caption("Smart Civil Engineering Suite")
    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "🏠 Dashboard",
            "🏢 Projects",
            "📐 Civil Calculators",
            "📋 BOQ & Estimation",
            "🧱 Materials",
            "👷 Labour",
            "💳 Expenses",
            "📊 Reports",
            "🛡️ Safety",
            "⚙️ Settings"
        ]
    )

    st.divider()
    st.caption("BuildPro v1.0")
    st.caption("Civil Engineering Management System")


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🏗️ BuildPro</h1>
        <p>Smart Civil Engineering Management System</p>
    </div>
    """, unsafe_allow_html=True)

    conn = get_connection()

    projects = pd.read_sql_query(
        "SELECT budget, progress, status FROM projects",
        conn
    )

    expenses = pd.read_sql_query(
        "SELECT amount, category FROM expenses",
        conn
    )

    boq_total = pd.read_sql_query(
        "SELECT COALESCE(SUM(amount), 0) AS total FROM boq",
        conn
    ).iloc[0]["total"]

    conn.close()

    active_projects = (
        len(
            projects[
                projects["status"].isin(
                    ["Planning", "In Progress"]
                )
            ]
        )
        if not projects.empty
        else 0
    )

    total_budget = (
        projects["budget"].sum()
        if not projects.empty
        else 0
    )

    total_expenses = (
        expenses["amount"].sum()
        if not expenses.empty
        else 0
    )

    average_progress = (
        projects["progress"].mean()
        if not projects.empty
        else 0
    )

    st.markdown(
        '<div class="section-title">Project Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">ACTIVE PROJECTS</div>
            <div class="metric-value">{active_projects}</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">TOTAL BUDGET</div>
            <div class="metric-value">₹{total_budget:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">TOTAL EXPENSES</div>
            <div class="metric-value">₹{total_expenses:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">BOQ VALUE</div>
            <div class="metric-value">₹{boq_total:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Project Analytics</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2)

    with chart1:

        if not projects.empty:

            conn = get_connection()

            progress_data = pd.read_sql_query(
                """
                SELECT
                    name AS Project,
                    progress AS Progress
                FROM projects
                """,
                conn
            )

            conn.close()

            fig = px.bar(
                progress_data,
                x="Project",
                y="Progress",
                text="Progress",
                title="Project Progress (%)"
            )

            fig.update_layout(
                yaxis_range=[0, 100],
                height=350,
                plot_bgcolor="white",
                paper_bgcolor="white"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        else:
            st.info(
                "Create a project to see progress analytics."
            )

    with chart2:

        if not expenses.empty:

            category_data = (
                expenses
                .groupby("category")["amount"]
                .sum()
                .reset_index()
            )

            fig2 = px.pie(
                category_data,
                names="category",
                values="amount",
                hole=0.45,
                title="Expense Distribution"
            )

            fig2.update_layout(
                height=350,
                paper_bgcolor="white"
            )

            st.plotly_chart(
                fig2,
                width="stretch"
            )

        else:
            st.info(
                "Add expenses to see expense analytics."
            )

    st.markdown(
        '<div class="section-title">BuildPro Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-box">

    <h3>🚀 Smart Construction Management</h3>

    BuildPro helps manage construction projects,
    material estimation, BOQ, labour, expenses,
    safety and civil engineering calculations
    from one professional platform.

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# PROJECTS
# =========================================================

elif page == "🏢 Projects":

    st.title("🏢 Project Management")

    col1, col2 = st.columns(2)

    with col1:

        project_name = st.text_input(
            "Project Name *",
            placeholder="Example: Green Villa"
        )

        client = st.text_input(
            "Client Name",
            placeholder="Example: Rahul Sharma"
        )

        location = st.text_input(
            "Site Location",
            placeholder="Example: Delhi"
        )

    with col2:

        budget = st.number_input(
            "Project Budget (₹)",
            min_value=0.0,
            step=1000.0
        )

        progress = st.slider(
            "Project Progress (%)",
            0,
            100,
            0
        )

        status = st.selectbox(
            "Project Status",
            [
                "Planning",
                "In Progress",
                "Completed",
                "On Hold"
            ]
        )

    if st.button(
        "➕ Create Project",
        type="primary",
        width="stretch"
    ):

        if project_name.strip():

            conn = get_connection()

            conn.execute(
                """
                INSERT INTO projects
                (name, client, location, budget, progress, status)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    project_name,
                    client,
                    location,
                    budget,
                    progress,
                    status
                )
            )

            conn.commit()
            conn.close()

            st.success(
                f"✅ {project_name} created successfully!"
            )

            st.rerun()

        else:

            st.warning(
                "Please enter project name."
            )

    st.subheader("📋 Saved Projects")

    conn = get_connection()

    data = pd.read_sql_query(
        """
        SELECT
            name AS Project,
            client AS Client,
            location AS Location,
            budget AS Budget,
            progress AS "Progress %",
            status AS Status
        FROM projects
        ORDER BY id DESC
        """,
        conn
    )

    conn.close()

    if data.empty:
        st.info("No projects added yet.")
    else:
        st.dataframe(
            data,
            width="stretch",
            hide_index=True
        )


# =========================================================
# CIVIL CALCULATORS
# =========================================================

elif page == "📐 Civil Calculators":

    st.title("📐 Civil Engineering Calculators")

    calculator = st.selectbox(
        "Select Calculator",
        [
            "Concrete Volume",
            "Brick Quantity",
            "Steel Weight"
        ]
    )

    st.divider()

    if calculator == "Concrete Volume":

        st.subheader("🏗️ Concrete Volume")

        c1, c2, c3 = st.columns(3)

        with c1:
            length = st.number_input(
                "Length (m)",
                min_value=0.0
            )

        with c2:
            width = st.number_input(
                "Width (m)",
                min_value=0.0
            )

        with c3:
            depth = st.number_input(
                "Depth (m)",
                min_value=0.0
            )

        if st.button(
            "Calculate",
            type="primary",
            width="stretch"
        ):

            volume = length * width * depth

            st.success(
                f"Concrete Volume = {volume:.3f} m³"
            )

    elif calculator == "Brick Quantity":

        st.subheader("🧱 Brick Quantity")

        length = st.number_input(
            "Wall Length (m)",
            min_value=0.0
        )

        height = st.number_input(
            "Wall Height (m)",
            min_value=0.0
        )

        thickness = st.number_input(
            "Wall Thickness (m)",
            min_value=0.0
        )

        if st.button(
            "Calculate Bricks",
            type="primary",
            width="stretch"
        ):

            wall_volume = (
                length * height * thickness
            )

            brick_volume = (
                0.19 * 0.09 * 0.09
            )

            bricks = (
                wall_volume / brick_volume
                if brick_volume > 0
                else 0
            )

            st.success(
                f"Approx. Bricks Required = {bricks:,.0f}"
            )

    elif calculator == "Steel Weight":

        st.subheader("🔩 Steel Weight")

        diameter = st.number_input(
            "Bar Diameter (mm)",
            min_value=0.0
        )

        length = st.number_input(
            "Bar Length (m)",
            min_value=0.0
        )

        if st.button(
            "Calculate Weight",
            type="primary",
            width="stretch"
        ):

            weight = (
                diameter ** 2 * length / 162
            )

            st.success(
                f"Approx. Steel Weight = {weight:.2f} kg"
            )


# =========================================================
# BOQ & ESTIMATION
# =========================================================

elif page == "📋 BOQ & Estimation":

    st.title("📋 BOQ & Cost Estimation")

    st.write(
        "Prepare professional Bill of Quantities and estimate construction cost."
    )

    st.divider()

    st.subheader("➕ Add BOQ Item")

    col1, col2 = st.columns(2)

    with col1:

        item = st.text_input(
            "Item Name *",
            placeholder="Example: RCC Concrete"
        )

        description = st.text_input(
            "Description",
            placeholder="Example: M20 grade concrete"
        )

        quantity = st.number_input(
            "Quantity",
            min_value=0.0,
            step=0.01
        )

    with col2:

        unit = st.selectbox(
            "Unit",
            [
                "m³",
                "m²",
                "m",
                "Nos",
                "Kg",
                "Tonne",
                "Bag",
                "Litre"
            ]
        )

        rate = st.number_input(
            "Rate (₹)",
            min_value=0.0,
            step=10.0
        )

        amount = quantity * rate

        st.metric(
            "Item Amount",
            f"₹{amount:,.2f}"
        )

    if st.button(
        "➕ Add BOQ Item",
        type="primary",
        width="stretch"
    ):

        if item.strip():

            conn = get_connection()

            conn.execute(
                """
                INSERT INTO boq
                (
                    item,
                    description,
                    quantity,
                    unit,
                    rate,
                    amount
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    item,
                    description,
                    quantity,
                    unit,
                    rate,
                    amount
                )
            )

            conn.commit()
            conn.close()

            st.success(
                f"✅ {item} added to BOQ."
            )

            st.rerun()

        else:

            st.warning(
                "Please enter item name."
            )

    st.divider()

    st.subheader("📑 BOQ Items")

    conn = get_connection()

    boq = pd.read_sql_query(
        """
        SELECT
            id AS ID,
            item AS Item,
            description AS Description,
            quantity AS Quantity,
            unit AS Unit,
            rate AS "Rate (₹)",
            amount AS "Amount (₹)"
        FROM boq
        ORDER BY id DESC
        """,
        conn
    )

    conn.close()

    if boq.empty:

        st.info(
            "No BOQ items added yet."
        )

    else:

        st.dataframe(
            boq,
            width="stretch",
            hide_index=True
        )

        subtotal = boq["Amount (₹)"].sum()

        gst = subtotal * 0.18

        grand_total = subtotal + gst

        st.divider()

        t1, t2, t3 = st.columns(3)

        with t1:
            st.metric(
                "BOQ Subtotal",
                f"₹{subtotal:,.2f}"
            )

        with t2:
            st.metric(
                "GST (18%)",
                f"₹{gst:,.2f}"
            )

        with t3:
            st.metric(
                "Grand Total",
                f"₹{grand_total:,.2f}"
            )

        st.success(
            f"💰 Estimated Construction Cost: ₹{grand_total:,.2f}"
        )


# =========================================================
# MATERIALS
# =========================================================

elif page == "🧱 Materials":

    st.title("🧱 Material Inventory")

    material = st.text_input(
        "Material Name"
    )

    quantity = st.number_input(
        "Quantity",
        min_value=0.0
    )

    unit = st.selectbox(
        "Unit",
        [
            "Bag",
            "Kg",
            "Tonne",
            "m³",
            "Nos",
            "Litre"
        ]
    )

    rate = st.number_input(
        "Rate (₹)",
        min_value=0.0
    )

    if st.button(
        "Add Material",
        type="primary",
        width="stretch"
    ):

        if material.strip():

            conn = get_connection()

            conn.execute(
                """
                INSERT INTO materials
                (name, quantity, unit, rate)
                VALUES (?, ?, ?, ?)
                """,
                (
                    material,
                    quantity,
                    unit,
                    rate
                )
            )

            conn.commit()
            conn.close()

            st.success(
                f"✅ {material} added."
            )

            st.rerun()

        else:

            st.warning(
                "Please enter material name."
            )

    st.subheader("📦 Current Materials")

    conn = get_connection()

    materials = pd.read_sql_query(
        """
        SELECT
            name AS Material,
            quantity AS Quantity,
            unit AS Unit,
            rate AS "Rate (₹)"
        FROM materials
        ORDER BY id DESC
        """,
        conn
    )

    conn.close()

    if materials.empty:
        st.info("No materials added yet.")
    else:
        st.dataframe(
            materials,
            width="stretch",
            hide_index=True
        )


# =========================================================
# LABOUR
# =========================================================

elif page == "👷 Labour":

    st.title("👷 Labour Management")

    name = st.text_input(
        "Worker Name"
    )

    role = st.selectbox(
        "Worker Type",
        [
            "Mason",
            "Helper",
            "Electrician",
            "Plumber",
            "Carpenter",
            "Other"
        ]
    )

    wage = st.number_input(
        "Daily Wage (₹)",
        min_value=0.0
    )

    working_days = st.number_input(
        "Working Days",
        min_value=0,
        step=1
    )

    if st.button(
        "Add Worker",
        type="primary",
        width="stretch"
    ):

        if name.strip():

            conn = get_connection()

            conn.execute(
                """
                INSERT INTO labour
                (name, role, daily_wage, working_days)
                VALUES (?, ?, ?, ?)
                """,
                (
                    name,
                    role,
                    wage,
                    working_days
                )
            )

            conn.commit()
            conn.close()

            st.success(
                f"✅ {name} added."
            )

            st.rerun()

        else:

            st.warning(
                "Please enter worker name."
            )

    st.subheader("👷 Labour Records")

    conn = get_connection()

    labour = pd.read_sql_query(
        """
        SELECT
            name AS Worker,
            role AS Role,
            daily_wage AS "Daily Wage",
            working_days AS "Working Days"
        FROM labour
        ORDER BY id DESC
        """,
        conn
    )

    conn.close()

    if labour.empty:
        st.info("No labour records added yet.")
    else:
        st.dataframe(
            labour,
            width="stretch",
            hide_index=True
        )


# =========================================================
# EXPENSES
# =========================================================

elif page == "💳 Expenses":

    st.title("💳 Expense Management")

    category = st.selectbox(
        "Expense Category",
        [
            "Material",
            "Labour",
            "Transport",
            "Equipment",
            "Other"
        ]
    )

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0
    )

    description = st.text_input(
        "Description"
    )

    if st.button(
        "Add Expense",
        type="primary",
        width="stretch"
    ):

        conn = get_connection()

        conn.execute(
            """
            INSERT INTO expenses
            (category, amount, description)
            VALUES (?, ?, ?)
            """,
            (
                category,
                amount,
                description
            )
        )

        conn.commit()
        conn.close()

        st.success(
            f"✅ Expense ₹{amount:,.2f} added."
        )

        st.rerun()

    st.subheader("💰 Expense Records")

    conn = get_connection()

    expenses = pd.read_sql_query(
        """
        SELECT
            category AS Category,
            amount AS "Amount (₹)",
            description AS Description,
            date AS Date
        FROM expenses
        ORDER BY date DESC
        """,
        conn
    )

    conn.close()

    if expenses.empty:
        st.info("No expenses added yet.")
    else:
        st.dataframe(
            expenses,
            width="stretch",
            hide_index=True
        )


# =========================================================
# REPORTS
# =========================================================

elif page == "📊 Reports":

    st.title("📊 Reports & Analytics")

    conn = get_connection()

    projects_count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM projects",
        conn
    ).iloc[0]["total"]

    materials_count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM materials",
        conn
    ).iloc[0]["total"]

    labour_count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM labour",
        conn
    ).iloc[0]["total"]

    expenses_total = pd.read_sql_query(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM expenses
        """,
        conn
    ).iloc[0]["total"]

    boq_total = pd.read_sql_query(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM boq
        """,
        conn
    ).iloc[0]["total"]

    conn.close()

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Projects",
        int(projects_count)
    )

    c2.metric(
        "Materials",
        int(materials_count)
    )

    c3.metric(
        "Workers",
        int(labour_count)
    )

    c4.metric(
        "Expenses",
        f"₹{expenses_total:,.0f}"
    )

    c5.metric(
        "BOQ Value",
        f"₹{boq_total:,.0f}"
    )


# =========================================================
# SAFETY
# =========================================================

elif page == "🛡️ Safety":

    st.title("🛡️ Construction Site Safety")

    st.write(
        "Daily Site Safety Checklist"
    )

    checks = [
        "Helmet / PPE",
        "Safety Shoes",
        "Gloves",
        "Scaffolding Safety",
        "Electrical Safety",
        "Fire Safety",
        "Site Cleanliness"
    ]

    for item in checks:
        st.checkbox(item)

    if st.button(
        "Save Safety Checklist",
        type="primary",
        width="stretch"
    ):

        st.success(
            "✅ Safety checklist completed."
        )


# =========================================================
# SETTINGS
# =========================================================

elif page == "⚙️ Settings":

    st.title("⚙️ Settings")

    company = st.text_input(
        "Company / Contractor Name"
    )

    engineer = st.text_input(
        "Engineer Name"
    )

    currency = st.selectbox(
        "Currency",
        [
            "₹ INR",
            "$ USD",
            "€ EUR"
        ]
    )

    if st.button(
        "Save Settings",
        type="primary",
        width="stretch"
    ):

        st.success(
            "✅ Settings saved successfully."
        )