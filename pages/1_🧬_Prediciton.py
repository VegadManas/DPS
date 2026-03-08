import streamlit as st
import pickle
import pandas as pd
import os

st.set_page_config(page_title="DPS", page_icon="🧬")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@st.cache_resource
def load_model():
    with open(os.path.join(BASE_DIR, 'modelpickle'), 'rb') as f:
        return pickle.load(f)

model = load_model()

SMOKING_OPTIONS = {
    'Non-smoker / No Info': 'non-smoker',
    'Current smoker':       'current',
    'Past smoker':          'past_smoker'
}

def preprocess_data(gender, age, hypertension, heart_disease, smoking_display,
                    bmi, HbA1c_level, blood_glucose_level):
    smoking_value = SMOKING_OPTIONS[smoking_display]
    data = pd.DataFrame({
        'gender':              [gender],
        'age':                 [age],
        'hypertension':        [int(hypertension)],
        'heart_disease':       [int(heart_disease)],
        'smoking_history':     [smoking_value],
        'bmi':                 [bmi],
        'HbA1c_level':         [HbA1c_level],
        'blood_glucose_level': [blood_glucose_level]
    })
    return data

def get_risk_tier(probability):
    if probability < 30:
        return "Low Risk", "🟢", "success"
    elif probability < 70:
        return "Medium Risk", "🟡", "warning"
    else:
        return "High Risk", "🔴", "error"

def main():
    st.title("Diabetes Prediction Web Application")

    st.sidebar.subheader("Enter Patient Information:")
    user            = st.sidebar.text_input("Name")
    gender          = st.sidebar.radio("Gender", ('Male', 'Female'))
    age             = st.sidebar.number_input("Age", min_value=0, max_value=150, step=1, value=30)
    hypertension    = st.sidebar.checkbox("Hypertension")
    heart_disease   = st.sidebar.checkbox("Heart Disease")
    smoking_display = st.sidebar.selectbox("Smoking History", list(SMOKING_OPTIONS.keys()))
    bmi             = st.sidebar.number_input("BMI", min_value=10.0, max_value=100.0, step=0.1, value=25.0)
    hba1c_level     = st.sidebar.number_input("HbA1c Level (%)", min_value=0.0, max_value=20.0, step=0.1, value=5.0)
    blood_glucose   = st.sidebar.number_input("Blood Glucose Level (mg/dL)", min_value=0, max_value=500, step=1, value=100)

    input_data = preprocess_data(gender, age, hypertension, heart_disease,
                                 smoking_display, bmi, hba1c_level, blood_glucose)

    if st.sidebar.button("Diabetes Test Result 🔮"):
        # ── Probability ──────────────────────────────────────────────────────
        proba       = model.predict_proba(input_data)[0][1]  # probability of diabetic class
        probability = round(proba * 100, 1)
        tier, icon, alert_type = get_risk_tier(probability)

        st.markdown("---")
        st.subheader(f"Results for: **{user if user else 'Patient'}**")

        # ── Risk Probability Score ────────────────────────────────────────────
        st.markdown("#### 📊 Diabetes Risk Probability")
        st.metric(label="Risk Score", value=f"{probability}%")
        st.progress(int(probability))

        st.markdown("---")

        # ── Risk Tier ─────────────────────────────────────────────────────────
        st.markdown("#### 🏷️ Risk Category")

        if alert_type == "success":
            st.success(f"{icon} **{tier}** — {probability}% chance of diabetes")
            st.write("✅ Your risk is low. Keep maintaining a healthy lifestyle!")

        elif alert_type == "warning":
            st.warning(f"{icon} **{tier}** — {probability}% chance of diabetes")
            st.write("⚠️ Moderate risk detected. Consider consulting a doctor and reviewing your diet & exercise habits.")

        else:
            st.error(f"{icon} **{tier}** — {probability}% chance of diabetes")
            st.write("🚨 High risk detected. Please consult a healthcare professional as soon as possible.")

        st.markdown("---")

        # ── Risk Tier Legend ──────────────────────────────────────────────────
        st.markdown("#### 📋 Risk Tier Guide")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.success("🟢 Low Risk\n\n0% – 30%")
        with col2:
            st.warning("🟡 Medium Risk\n\n30% – 70%")
        with col3:
            st.error("🔴 High Risk\n\n70% – 100%")

    else:
        st.markdown("---")
        st.info("👈 Fill in the patient details on the left and click **Diabetes Test Result 🔮** to see the analysis.")

    # ── Patient summary in sidebar ────────────────────────────────────────────
    st.sidebar.markdown("---")
    st.sidebar.subheader("Patient Summary:")
    st.sidebar.write("Name:", user if user else "—")
    st.sidebar.write("Gender:", gender)
    st.sidebar.write("Age:", age)
    st.sidebar.write("Hypertension:", "Yes" if hypertension else "No")
    st.sidebar.write("Heart Disease:", "Yes" if heart_disease else "No")
    st.sidebar.write("Smoking History:", smoking_display)
    st.sidebar.write("BMI:", bmi)
    st.sidebar.write("HbA1c Level (%):", hba1c_level)
    st.sidebar.write("Blood Glucose Level (mg/dL):", blood_glucose)

if __name__ == '__main__':
    main()