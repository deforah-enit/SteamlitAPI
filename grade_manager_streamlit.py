import streamlit as st

# 1. Title
st.title("Student Grade System")
st.write("Enter your mark to calculate your grade.")

# 2. Get inputs from the user
score = st.number_input("Enter your mark (0-100):", min_value=0, max_value=100)
grade = "NA"
# 3. Button to calculate
if st.button("Calculate Grade"):
    if score < 0 or score > 100:
        st.error(f"Invalid score. Please enter a number between 0 and 100.")
    elif score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "E"
    st.write(f"Mark: {score} -> Grade: {grade}")