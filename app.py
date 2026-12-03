
import streamlit as st
import pandas as pd

# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide"
)

# ---------------------------------------
# CUSTOM STYLING
# ---------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #12345a;
}
h2, h3 {
    color: #24527a;
}
.stMetric {
    background-color: #ffffff;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------
# HEADER
# ---------------------------------------

st.title("📈 Investment Robo Advisor")
st.subheader("Smart Portfolio Allocation & Investment Planning")

st.write(
    "An educational investment planning tool that evaluates "
    "your risk tolerance and suggests a model portfolio."
)

st.divider()

# ---------------------------------------
# SIDEBAR
# ---------------------------------------

st.sidebar.header("Investor Information")

name = st.sidebar.text_input("Investor Name", "Investor")

currency = st.sidebar.selectbox(
    "Currency",
    ["PKR", "USD", "GBP", "EUR"]
)

investment = st.sidebar.number_input(
    "Initial Investment",
    min_value=100.0,
    value=100000.0,
    step=1000.0
)

monthly_contribution = st.sidebar.number_input(
    "Monthly Investment",
    min_value=0.0,
    value=10000.0,
    step=1000.0
)

investment_years = st.sidebar.slider(
    "Investment Period (Years)",
    min_value=1,
    max_value=30,
    value=10
)

st.sidebar.divider()
st.sidebar.caption("Investor Risk Assessment")

# ---------------------------------------
# RISK ASSESSMENT
# ---------------------------------------

st.header("1. Risk Assessment")

st.write("Answer these questions to determine your investment risk profile.")

risk_questions = [
    (
        "How would you react if your portfolio lost 20% of its value?",
        [
            ("Sell everything immediately", 1),
            ("Sell some investments", 2),
            ("Hold my investments", 3),
            ("Invest more at lower prices", 4)
        ]
    ),
    (
        "What is your investment objective?",
        [
            ("Capital preservation", 1),
            ("Regular income", 2),
            ("Long-term capital growth", 3),
            ("Maximum long-term growth", 4)
        ]
    ),
    (
        "What is your investment experience?",
        [
            ("No experience", 1),
            ("Limited experience", 2),
            ("Moderate experience", 3),
            ("Extensive experience", 4)
        ]
    ),
    (
        "When do you expect to withdraw your investment?",
        [
            ("Within 1 year", 1),
            ("1–3 years", 2),
            ("3–7 years", 3),
            ("More than 7 years", 4)
        ]
    ),
    (
        "How comfortable are you with market fluctuations?",
        [
            ("Not comfortable", 1),
            ("Slightly comfortable", 2),
            ("Moderately comfortable", 3),
            ("Very comfortable", 4)
        ]
    )
]

scores = []

for index, (question, options) in enumerate(risk_questions):
    answer = st.radio(
        question,
        options,
        format_func=lambda x: x[0],
        key=f"risk_{index}"
    )
    scores.append(answer[1])

risk_score = sum(scores)

# ---------------------------------------
# RISK PROFILES
# ---------------------------------------

if risk_score <= 8:
    profile = "Conservative"
    expected_return = 0.05

    allocation = {
        "Equities": 20,
        "Bonds": 60,
        "Cash": 20
    }

elif risk_score <= 13:
    profile = "Moderate"
    expected_return = 0.07

    allocation = {
        "Equities": 45,
        "Bonds": 40,
        "Cash": 15
    }

elif risk_score <= 17:
    profile = "Growth"
    expected_return = 0.09

    allocation = {
        "Equities": 70,
        "Bonds": 20,
        "Cash": 10
    }

else:
    profile = "Aggressive"
    expected_return = 0.11

    allocation = {
        "Equities": 85,
        "Bonds": 10,
        "Cash": 5
    }

# ---------------------------------------
# DISPLAY RESULTS
# ---------------------------------------

st.divider()

st.header("2. Your Investment Profile")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Risk Score", f"{risk_score}/20")

with col2:
    st.metric("Risk Profile", profile)

with col3:
    st.metric("Investment Duration", f"{investment_years} Years")

st.success(f"Hello {name}! Your model investor profile is: {profile}.")

# ---------------------------------------
# PORTFOLIO ALLOCATION
# ---------------------------------------

st.header("3. Recommended Model Portfolio")

allocation_df = pd.DataFrame({
    "Asset Class": allocation.keys(),
    "Allocation (%)": allocation.values()
})

allocation_df["Investment Amount"] = (
    allocation_df["Allocation (%)"] / 100 * investment
)

allocation_df["Investment Amount"] = (
    allocation_df["Investment Amount"].round(2)
)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Asset Allocation")

    st.dataframe(
        allocation_df,
        use_container_width=True,
        hide_index=True
    )

with col2:
    st.subheader("Portfolio Distribution")

    st.bar_chart(
        allocation_df.set_index("Asset Class")["Allocation (%)"],
        color="#2471A3"
    )

# ---------------------------------------
# INVESTMENT PROJECTION
# ---------------------------------------

st.divider()

st.header("4. Investment Growth Projection")

st.write(
    "The following projection uses an illustrative annual "
    "return assumption based on the selected risk profile."
)

# Monthly compounding calculation

monthly_rate = expected_return / 12
total_months = investment_years * 12

future_value_initial = (
    investment * (1 + monthly_rate) ** total_months
)

if monthly_rate > 0:
    future_value_contributions = (
        monthly_contribution
        * (((1 + monthly_rate) ** total_months - 1) / monthly_rate)
    )
else:
    future_value_contributions = (
        monthly_contribution * total_months
    )

future_value = (
    future_value_initial + future_value_contributions
)

total_invested = (
    investment + monthly_contribution * total_months
)

estimated_gain = future_value - total_invested

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Invested",
        f"{currency} {total_invested:,.2f}"
    )

with col2:
    st.metric(
        "Estimated Future Value",
        f"{currency} {future_value:,.2f}"
    )

with col3:
    st.metric(
        "Estimated Investment Gain",
        f"{currency} {estimated_gain:,.2f}"
    )

st.caption(
    f"Illustrative assumed annual return: {expected_return * 100:.1f}%"
)

# ---------------------------------------
# YEAR-BY-YEAR PROJECTION
# ---------------------------------------

projection_data = []

for year in range(investment_years + 1):

    months = year * 12

    initial_value = (
        investment * (1 + monthly_rate) ** months
    )

    if monthly_rate > 0 and months > 0:
        contribution_value = (
            monthly_contribution
            * ((1 + monthly_rate) ** months - 1)
            / monthly_rate
        )
    else:
        contribution_value = monthly_contribution * months

    portfolio_value = initial_value + contribution_value

    projection_data.append({
        "Year": year,
        "Invested Amount": (
            investment + monthly_contribution * months
        ),
        "Projected Portfolio Value": round(portfolio_value, 2)
    })

projection_df = pd.DataFrame(projection_data)

st.subheader("Portfolio Growth Over Time")

chart_df = projection_df.set_index("Year")[
    ["Invested Amount", "Projected Portfolio Value"]
]

st.line_chart(chart_df)

with st.expander("View Year-by-Year Projection"):
    st.dataframe(
        projection_df.style.format({
            "Invested Amount": "{:,.2f}",
            "Projected Portfolio Value": "{:,.2f}"
        }),
        use_container_width=True
    )

# ---------------------------------------
# DOWNLOAD REPORT
# ---------------------------------------

st.divider()

st.header("5. Download Your Investment Report")

report = allocation_df.copy()

report["Investor"] = name
report["Risk Profile"] = profile
report["Risk Score"] = risk_score
report["Investment Period"] = investment_years
report["Currency"] = currency
report["Expected Annual Return (%)"] = expected_return * 100
report["Projected Portfolio Value"] = future_value

csv_data = report.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Portfolio Report (CSV)",
    data=csv_data,
    file_name="investment_robo_advisor_report.csv",
    mime="text/csv"
)

# ---------------------------------------
# DISCLAIMER
# ---------------------------------------

st.divider()

st.header("Important Investment Disclaimer")

st.warning("""
This application is an educational investment planning prototype.

- It is not a licensed financial advisor.
- Portfolio allocations are illustrative model allocations.
- Expected returns are assumptions, not guaranteed returns.
- Actual investments may lose value, including the entire amount invested.
- Inflation, taxes, transaction fees, currency fluctuations,
  and market volatility are not included.
- The risk questionnaire is a simplified educational assessment.
- Consider your financial circumstances and consult a qualified
  financial professional before making investment decisions.

No actual trades or investment transactions are executed by this application.
""")

st.caption("Investment Robo Advisor | Educational Prototype | Version 1.0")

