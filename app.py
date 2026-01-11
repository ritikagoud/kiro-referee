import streamlit as st
from referee import compare_ec2_lambda

st.set_page_config(page_title="The Referee", layout="centered")

st.title("🧑‍⚖️ The Referee")
st.write("Compare AWS EC2 and AWS Lambda based on your requirements")

traffic = st.selectbox(
    "Traffic Pattern",
    ["Spiky", "Steady"]
)

budget = st.selectbox(
    "Budget Sensitivity",
    ["Low", "Medium"]
)

complexity = st.selectbox(
    "Application Complexity",
    ["Low", "High"]
)

if st.button("Compare Options"):
    result = compare_ec2_lambda(traffic, budget, complexity)

    st.subheader("🖥️ AWS EC2")
    st.write("✅ Pros")
    st.write(result["EC2"]["pros"])
    st.write("❌ Cons")
    st.write(result["EC2"]["cons"])

    st.subheader("⚡ AWS Lambda")
    st.write("✅ Pros")
    st.write(result["Lambda"]["pros"])
    st.write("❌ Cons")
    st.write(result["Lambda"]["cons"])

    st.success(result["verdict"])
