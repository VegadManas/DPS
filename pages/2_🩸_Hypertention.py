import streamlit as st

def classify_hypertension(systolic, diastolic):
    if systolic < 120 and diastolic < 80:
        return "Optimal", "does not have hypertension"
    elif 120 <= systolic <= 129 and 80 <= diastolic <= 84:
        return "Normal", "has hypertension"
    elif 130 <= systolic <= 139 or 85 <= diastolic <= 89:
        return "High Normal", "has hypertension"
    elif 140 <= systolic <= 159 or 90 <= diastolic <= 99:
        return "Grade 1 Hypertension", "has hypertension"
    elif 160 <= systolic <= 179 or 100 <= diastolic <= 109:
        return "Grade 2 Hypertension", "has hypertension"
    elif systolic >= 180 or diastolic >= 110:
        return "Grade 3 Hypertension", "has hypertension"
    elif systolic >= 140 and diastolic < 90:
        return "Isolated Systolic Hypertension", "has hypertension"
    elif systolic < 140 and diastolic >= 90:
        return "Isolated Diastolic Hypertension", "has hypertension"
    else:
        return "Invalid input", "Invalid"

def main():
    st.title("Hypertension Calculator")
    st.markdown(
        """
        <style>
        .reportview-container {
            background: black;
            color: white;
        }
        .sidebar .sidebar-content {
            background: #1E1E1E;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    st.sidebar.write("Systolic Blood Pressure (SBP):")
    st.sidebar.write("The top number in a blood pressure reading, representing the pressure in your blood vessels when your heart beats.")
    st.sidebar.write("Diastolic Blood Pressure (DBP):")
    st.sidebar.write("The bottom number in a blood pressure reading, representing the pressure in your blood vessels when your heart rests between beats.")
    st.sidebar.write("mmHg (millimeters of mercury):")
    st.sidebar.write("The unit of measurement for blood pressure.")
 
 
 
    # Input fields for systolic and diastolic blood pressure
    systolic = st.number_input("Enter systolic blood pressure (mmHg):", step=1)
    diastolic = st.number_input("Enter diastolic blood pressure (mmHg):", step=1)
    st.markdown("---")

    # Classification button
    if st.button("Classify 🏷️", key="classify_button"):
        # Perform classification
        classification, status = classify_hypertension(systolic, diastolic)
        st.markdown("---")
        
        # Display classification result
        st.markdown(f"**Blood Pressure Classification:** {classification}")
        if classification in ["Optimal", "Normal", "High Normal"]:
            st.write(f"This individual {status}")
        else:
            st.write(f"This individual {status}")

if __name__ == "__main__":
    main()
