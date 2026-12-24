import streamlit as st

st.title("Grade Calculator")

student = st.number_input(label="Student score", value=10, min_value=0)
total = st.number_input(label="Total score", value=10, min_value=1)

if st.button("Calculate"):

    result = student / total * 100
    st.subheader(f"Percentage: {result}%")

    if result >= 80:

        st.success("Congratulations ! You passed.")

    elif result >= 40:
    
            st.error("You must study more !")

    elif result >= 0:
        
            st.warning("You should follow a treatment plan to monitor your condition and mental abilities.")

print(17 // 5)
