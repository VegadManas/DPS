import streamlit as st

st.set_page_config(page_title="BMI", page_icon=":🏋🏻‍:")

def calculate_bmi(weight, height):
    """
    Function to calculate BMI.
    Formula: BMI = weight (kg) / (height (m))^2
    """
    if height == 0:
        return "Invalid input"
    bmi = weight / (height / 100) ** 2
    return bmi

def interpret_bmi(bmi):
    """
    Function to interpret BMI results.
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    elif bmi >= 30:
        return "Obese"

def main():
    st.title("BMI Calculator")
    st.markdown("---")

    weight = st.number_input("Enter weight (kg):", min_value=0.0)
    height = st.number_input("Enter height (cm):", min_value=0.0)
    st.markdown("---")
    
    st.sidebar.title("Calculate BMI:")
    st.sidebar.write("Body Mass Index (BMI) is a measure of body fat based on height and weight.")
    st.sidebar.write("To calculate your BMI, please enter your height (in meters) and weight (in kilograms) below.")
    
    if st.button("Calculate BMI 📝"):
        bmi = calculate_bmi(weight, height)
        if bmi != "Invalid input":
            bmi_category = interpret_bmi(bmi)
            st.write(f"Your BMI: {bmi:.2f}")
            st.write(f"BMI Category: {bmi_category}")
        else:
            st.write("Invalid input. Please check your weight and height.")
            
    st.sidebar.title("BMI Categories:")
    st.sidebar.write("- Underweight: BMI < 18.5")
    st.sidebar.write("- Normal weight: 18.5 ≤ BMI < 25")
    st.sidebar.write("- Overweight: 25 ≤ BMI < 30")
    st.sidebar.write("- Obese: BMI ≥ 30")

if __name__ == "__main__":
    main()
