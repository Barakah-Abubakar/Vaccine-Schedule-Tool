import streamlit as st

# -------------------------------
# Page config
# -------------------------------
st.set_page_config(
    page_title="Vaccine Schedule Awareness Tool",
    layout="centered"
)

st.title("Vaccine Schedule Awareness Tool")
st.caption(
    "Educational tool to help caregivers understand recommended vaccines by age. "
    "This tool does NOT replace medical advice."
)

st.divider()

# -------------------------------
# Age Input (Dropdown)
# -------------------------------
st.subheader("Select Age Group")

age_group = st.selectbox(
    "Choose the age range:",
    [
        "At birth",
        "6 weeks",
        "10 weeks",
        "14 weeks",
        "6 months",
        "9 months",
        "12 months",
        "15–18 months",
        "2–5 years",
        "6–9 years",
        "9–14 years",
        "15–18 years"
    ]
)

# -------------------------------
# Vaccine Knowledge Base
# -------------------------------
vaccine_schedule = {
    "At birth": ["BCG", "OPV 0", "Hepatitis B"],
    "6 weeks": ["OPV 1", "Pentavalent 1", "PCV 1", "Rotavirus 1"],
    "10 weeks": ["OPV 2", "Pentavalent 2", "PCV 2", "Rotavirus 2"],
    "14 weeks": ["OPV 3", "Pentavalent 3", "PCV 3", "IPV"],
    "6 months": ["Vitamin A (1st dose)"],
    "9 months": ["Measles", "Yellow Fever", "Meningitis"],
    "12 months": ["Vitamin A"],
    "15–18 months": ["Measles (2nd dose)", "MMR (optional)"],
    "2–5 years": ["Vitamin A (every 6 months if due)"],
    "6–9 years": [],
    "9–14 years": ["HPV"],
    "15–18 years": ["Td booster (if due)"]
}

# Flatten schedule for logic
ordered_ages = list(vaccine_schedule.keys())

current_index = ordered_ages.index(age_group)

due_now = vaccine_schedule.get(age_group, [])
past_vaccines = [
    v for age in ordered_ages[:current_index]
    for v in vaccine_schedule.get(age, [])
]
future_vaccines = [
    v for age in ordered_ages[current_index + 1:]
    for v in vaccine_schedule.get(age, [])
]

# -------------------------------
# Output Section
# -------------------------------
st.divider()
st.subheader("Vaccination Guidance")

# Vaccines Due Now (Primary Focus)
st.markdown("### Vaccines Due Now")

if due_now:
    for v in due_now:
        st.write(f"- {v}")
else:
    st.info("No vaccines are specifically due at this age.")

# ⏳ Upcoming Vaccines
with st.expander("⏳ View Upcoming Vaccines"):
    if future_vaccines:
        for v in sorted(set(future_vaccines)):
            st.write(f"- {v}")
    else:
        st.write("No upcoming vaccines listed.")

# ⚠️ Possibly Missed Vaccines
with st.expander("⚠️ View Possibly Missed Vaccines"):
    if past_vaccines:
        for v in sorted(set(past_vaccines)):
            st.write(f"- {v}")
    else:
        st.write("No missed vaccines identified.")

# -------------------------------
# Disclaimer
# -------------------------------
st.divider()
st.caption(
    "⚠️ This tool is for awareness only. Vaccine availability and schedules may vary. "
    "Always confirm with a qualified healthcare provider."
)
