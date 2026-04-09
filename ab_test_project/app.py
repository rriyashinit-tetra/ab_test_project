import streamlit as st
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

st.title("📊 A/B Test Analysis Tool")

# Upload file
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.subheader("📁 Uploaded Data")
    st.write(data.head())

    # Check required columns
    if 'group' in data.columns and 'converted' in data.columns:

        # Group summary
        summary = data.groupby('group')['converted'].agg(['count', 'sum'])

        n_A = summary.loc['A', 'count']
        conv_A = summary.loc['A', 'sum']

        n_B = summary.loc['B', 'count']
        conv_B = summary.loc['B', 'sum']

        # Conversion rates
        rate_A = conv_A / n_A
        rate_B = conv_B / n_B

        st.subheader("📈 Conversion Rates")
        st.write(f"Version A: {rate_A:.2%}")
        st.write(f"Version B: {rate_B:.2%}")

        # Z-test
        conversions = [conv_A, conv_B]
        visitors = [n_A, n_B]

        z_stat, p_value = proportions_ztest(conversions, visitors)

        st.subheader("📊 Statistical Test")
        st.write(f"P-value: {p_value:.4f}")

        alpha = 0.05

        st.subheader("🏁 Result & Recommendation")

        if p_value < alpha:
            if rate_B > rate_A:
                st.success("✅ Version B is better")
                st.write("👉 Recommendation: Use Version B to increase conversions")
            else:
                st.success("✅ Version A is better")
                st.write("👉 Recommendation: Keep Version A")
        else:
            st.warning("❌ No significant difference")
            st.write("👉 Recommendation: Collect more data")

    else:
        st.error("❗ CSV must contain 'group' and 'converted' columns")