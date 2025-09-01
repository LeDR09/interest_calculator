import streamlit as st
import numpy as np
import pandas as pd 

# Calculate Simple Interest
def calculate_simple_interest(principal, rate, time):
    return [(principal + (principal * rate * t / 100)) for t in np.arange(1, time + 1)]

# Calculate Compound Interest
def calculate_compound_interest(principal, rate, time):
    return [principal * ((1 + rate / 100) ** t) for t in range(1, time + 1)]


# Display Data Frame and Bar Chart
def display_dataframe(si_result, ci_result):
    # Create DataFrame with Year as index
    data = {
        "Year": list(range(1, len(si_result)+1)),
        "Simple Interest": si_result,
        "Compound Interest": ci_result
    }
    df = pd.DataFrame(data).set_index("Year")  # Year as x-axis

    st.subheader("Interest Table")
    st.dataframe(df)

    st.subheader("Interest Growth Over Time")
    st.bar_chart(df , x_label='Years' , y_label='Amount (in Rs)')  # This will now show two bars per year



# Page config (always at the top)
st.set_page_config(
    page_title="Interest Calculator",
    page_icon="💰",
    layout="centered"
)

# Main Title
st.title("💰 INTEREST CALCULATOR")

st.markdown("Select the type of interest and enter your details below.")

# Sidebar
with st.sidebar:
    st.header("Options")
    interest_type = st.selectbox("Choose Interest Type", ["Simple Interest", "Compound Interest"])

# Main Input Section
st.subheader("Enter Your Details")

col1, col2, col3 = st.columns(3)
with col1:
    principal = st.number_input("Principal Amount", min_value=100.0, step=100.0)
with col2:
    rate = st.number_input("Rate of Interest (%)", min_value=1.0, step=0.1)
with col3:
    time = st.number_input("Time (Years)", min_value=1, step=1)

# Button + Output
if st.button("Calculate"):
    si_result = calculate_simple_interest(principal, rate, time)
    ci_result = calculate_compound_interest(principal, rate, time)

    # Get the last values
    si_final = si_result[-1]
    ci_final = ci_result[-1]

    if interest_type == "Simple Interest":
        if si_final >= ci_final:
            st.success(
                f'Your Simple Interest after {time} years will be: {si_final:.2f},  \n'
                f'which is {(si_final - ci_final):.2f} more than Compound Interest'
            )
        else:
            st.error(
                f'Your Simple Interest after {time} years will be: {si_final:.2f},  \n'
                f'which is {(ci_final - si_final):.2f} less than Compound Interest'
            )
    else:
        if ci_final >= si_final:
            st.success(
                f'Your Compound Interest after {time} years will be: {ci_final:.2f},  \n'
                f'which is {(ci_final - si_final):.2f} more than Simple Interest'
            )
        else:
            st.error(
                f'Your Compound Interest after {time} years will be: {ci_final:.2f},  \n'
                f'which is {(si_final - ci_final):.2f} less than Simple Interest'
            )

    display_dataframe(si_result, ci_result)


