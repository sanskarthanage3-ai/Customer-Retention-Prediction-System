import streamlit as st
import pandas as pd
import pickle
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ChurnGuard | Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111c32;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #60a5fa;
}

.subtitle {
    color: #94a3b8;
    font-size: 16px;
}

.metric-card {
    background: linear-gradient(135deg, #172554, #1e293b);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #334155;
    text-align: center;
}

.metric-title {
    color: #94a3b8;
    font-size: 15px;
}

.metric-value {
    color: #60a5fa;
    font-size: 27px;
    font-weight: bold;
}

.result-card {
    background: #172554;
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #334155;
    text-align: center;
}

.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    border: none;
    width: 100%;
    height: 50px;
    font-size: 17px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: white;
}

h2, h3 {
    color: #93c5fd;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD PICKLE FILES
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_objects():

    with open(os.path.join(BASE_DIR, 'trf1.pkl'), 'rb') as f:
        trf1 = pickle.load(f)

    with open(os.path.join(BASE_DIR, 'trf2.pkl'), 'rb') as f:
        trf2 = pickle.load(f)

    with open(os.path.join(BASE_DIR, 'model (1).pkl'), 'rb') as f:
        model = pickle.load(f)

    return trf1, trf2, model


trf1, trf2, model = load_objects()


# ==========================================
# GET ACTUAL CATEGORIES FROM TRAINED ENCODERS
# ==========================================

ohe_categories = trf2.named_transformers_['Ohe'].categories_

ordinal_categories = trf2.named_transformers_['Ore'].categories_


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">📊 ChurnGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Intelligent Customer Churn Prediction Dashboard</div>',
    unsafe_allow_html=True
)

st.write("")

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🚀 Churn Prediction ")

    st.write("Customer Analytics System")

    st.divider()

    st.markdown("### 📌 About Project")

    st.write(
        "This Machine Learning application predicts "
        "whether a customer is likely to leave a company."
    )

    st.divider()

    st.markdown("### 🛠️ Technologies")

    st.write("""
    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    - Machine Learning
    - Streamlit
    - excel dataset
    """)

    st.divider()

    st.caption("Developed as a Data Science Project")


# ==========================================
# DASHBOARD METRICS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">Project</div>
        <div class="metric-value">Churn AI</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">ML Algorithm</div>
        <div class="metric-value">Prediction</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">Analysis</div>
        <div class="metric-value">Customer</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()


# ==========================================
# CUSTOMER INFORMATION FORM
# ==========================================

st.header("👤 Customer Information")

st.write("Enter customer details to predict churn probability.")

with st.form("customer_form"):

    st.subheader("Personal Information")

    c1, c2, c3 = st.columns(3)

    with c1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=25
        )

    with c2:
        income = st.number_input(
            "Annual Income",
            min_value=0,
            value=50000
        )

    with c3:
        city = st.selectbox(
            "City",
            list(ohe_categories[1])
        )

    st.divider()

    st.subheader("Subscription Details")

    c4, c5, c6 = st.columns(3)

    with c4:
        tenure = st.number_input(
            "Tenure (Years)",
            min_value=0,
            max_value=100,
            value=2
        )

    with c5:
        contract = st.selectbox(
            "Contract Type",
            list(ohe_categories[0])
        )

    with c6:
        plan = st.selectbox(
            "Plan Type",
            list(ordinal_categories[0])
        )

    c7, c8, c9 = st.columns(3)

    with c7:
        monthly_spend = st.number_input(
            "Monthly Spend",
            min_value=0,
            value=1000
        )

    with c8:
        auto_pay = st.selectbox(
            "Auto Pay",
            list(ordinal_categories[1])
        )

    with c9:
        payment = st.selectbox(
            "Payment Method",
            list(ohe_categories[2])
        )

    st.divider()

    st.subheader("Customer Activity")

    c10, c11, c12 = st.columns(3)

    with c10:
        login_days = st.number_input(
            "Login Days Last Month",
            min_value=0,
            max_value=31,
            value=20
        )

    with c11:
        satisfaction = st.number_input(
            "Customer Satisfaction",
            min_value=0,
            max_value=10,
            value=7
        )

    with c12:
        support_calls = st.number_input(
            "Support Calls Last 6 Months",
            min_value=0,
            value=2
        )

    device = st.selectbox(
        "Primary Device",
        list(ohe_categories[3])
    )

    st.write("")

    submit = st.form_submit_button(
        "🔍 Predict Customer Churn"
    )


# ==========================================
# PREDICTION
# ==========================================

if submit:

    try:

        input_data = pd.DataFrame([{

            'Age': age,

            'Annual_Income': income,

            'Tenure_Years': tenure,

            'Monthly_Spend': monthly_spend,

            'Support_Calls_Last_6M': support_calls,

            'Login_Days_Last_Month': login_days,

            'Customer_Satisfaction': satisfaction,

            'Primary_Device': device,

            'Contract_Type': contract,

            'Auto_Pay': auto_pay,

            'Plan_Type': plan,

            'City': city,

            'Payment_Method': payment

        }])

        # Step 1: Missing Value Handling

        data = trf1.transform(input_data)

        # Step 2: Encoding and Scaling

        data = trf2.transform(data)

        # Step 3: Prediction

        prediction = model.predict(data)[0]

        st.divider()

        st.header("📈 Prediction Results")

        if prediction == 1:

            st.error("⚠️ Customer is likely to CHURN")

        else:

            st.success("✅ Customer is likely to STAY")

        # Probability

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(data)[0]

            churn_probability = float(probabilities[1]) * 100

            stay_probability = float(probabilities[0]) * 100

            r1, r2 = st.columns(2)

            with r1:

                st.metric(
                    "Churn Probability",
                    f"{churn_probability:.2f}%"
                )

            with r2:

                st.metric(
                    "Retention Probability",
                    f"{stay_probability:.2f}%"
                )

            st.progress(
                min(max(churn_probability / 100, 0.0), 1.0)
            )

            if churn_probability >= 70:

                st.warning("High Risk Customer")

            elif churn_probability >= 40:

                st.warning("Medium Risk Customer")

            else:

                st.success("Low Risk Customer")

        st.divider()

        with st.expander("View Customer Input Details"):

            st.dataframe(
                input_data,
                use_container_width=True
            )

        st.success("Prediction completed successfully!")

    except Exception as e:

        st.error(f"Prediction Error: {e}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <center>
        <p style="color:#64748b;">
        Customer Churn Prediction | Machine Learning Project
        </p>
    </center>
    """,
    unsafe_allow_html=True
)