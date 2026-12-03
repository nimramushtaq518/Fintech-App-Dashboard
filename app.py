
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Basic Investment Robo-Advisor")
st.write("Welcome to your personal investment planning demo.")

st.warning(
    "Educational purposes only. This application does not "
    "provide professional financial advice or execute trades."
)

# Investment allocations
ALLOCATIONS = {
    "Conservative": {
        "Stocks": 30,
        "Bonds": 60,
        "Cash": 10
    },
    "Moderate": {
        "Stocks": 60,
        "Bonds": 35,
        "Cash": 5
    },
    "Aggressive": {
        "Stocks": 85,
        "Bonds": 10,
        "Cash": 5
    }
}

# Risk assessment
st.header("1. Investor Information")

age = st.number_input(
    "Enter your age",
    min_value=18,
    max_value=100,
    value=25
)

investment_amount = st.number_input(
    "Investment amount",
    min_value=0,
    value=100000
)

investment_period = st.selectbox(
    "Investment period",
    ["1 year", "3 years", "5 years",
     "10 years", "15 years", "20 years"]
)

risk_tolerance = st.selectbox(
    "Risk tolerance",
    ["Low", "Medium", "High"]
)

investment_goal = st.selectbox(
    "Investment goal",
    ["Capital Preservation",
     "Balanced Growth",
     "Long-Term Growth"]
)

# Calculate risk profile
if st.button("Generate Investment Plan"):

    score = 0

    if investment_period in ["10 years", "15 years", "20 years"]:
        score += 30
    elif investment_period in ["5 years"]:
        score += 20
    else:
        score += 10

    if risk_tolerance == "High":
        score += 30
    elif risk_tolerance == "Medium":
        score += 20
    else:
        score += 10

    if investment_goal == "Long-Term Growth":
        score += 20
    elif investment_goal == "Balanced Growth":
        score += 15
    else:
        score += 5

    if age < 40:
        score += 20
    elif age < 60:
        score += 10

    # Determine risk profile
    if score <= 45:
        profile = "Conservative"
    elif score <= 70:
        profile = "Moderate"
    else:
        profile = "Aggressive"

    st.success(f"Your Investor Profile: {profile}")

    # Display allocation
    allocation = ALLOCATIONS[profile]

    st.header("2. Suggested Asset Allocation")

    data = pd.DataFrame({
        "Asset": list(allocation.keys()),
        "Percentage": list(allocation.values())
    })

    st.bar_chart(
        data.set_index("Asset")
    )

    # Calculate investment amounts
    st.header("3. Investment Breakdown")

    for asset, percentage in allocation.items():

        amount = investment_amount * percentage / 100

        st.write(
            f"**{asset}:** {percentage}% "
            f"= {amount:,.2f}"
        )

    # Summary
    st.header("4. Investment Summary")

    st.write(f"Risk Score: {score}/100")
    st.write(f"Risk Profile: {profile}")
    st.write(f"Investment Amount: {investment_amount:,.2f}")

    st.info(
        "This is an illustrative allocation, not a personalized "
        "buy/sell recommendation. Consider fees, taxes, "
        "diversification and your financial circumstances."
    )

st.sidebar.title("About")
st.sidebar.write(
    "Basic Investment Robo-Advisor\n\n"
    "Developed using Python and Streamlit."
)

