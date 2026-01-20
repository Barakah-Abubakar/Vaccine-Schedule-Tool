import streamlit as st

st.set_page_config(
    page_title="Nigeria Vaccine Schedule Awareness Tool",
    page_icon="💉",
    layout="centered"
)

st.title("💉 Nigeria Vaccine Schedule Awareness Tool")
st.caption("Educational use only. Not a diagnostic or medical decision tool.")
st.divider()

# -------------------------------
# AGE INPUT (NO SLIDER)
# -------------------------------
st.subheader("Enter Age")

age_unit = st.radio("Select age unit:", ["Months", "Years"], horizontal=True)

if age_unit == "Months":
    age = st.number_input(
        "Enter age in months:",
        min_value=0,
        max_value=60,
        step=1
    )
else:
    age = st.number_input(
        "Enter age in years:",
        min_value=5,
        max_value=30,
        step=1
    )

st.divider()

# -------------------------------
# RULE-BASED LOGIC
# -------------------------------
due_now = []
upcoming = []
missed = []

if age_unit == "Months":

    if age <= 1:
        due_now += ["BCG", "OPV 0", "Hepatitis B"]
        upcoming += ["Pentavalent 1", "PCV 1", "Rotavirus 1"]

    elif 6 <= age < 10:
        due_now += ["OPV 1", "Pentavalent 1", "PCV 1", "Rotavirus 1"]
        upcoming += ["OPV 2", "Pentavalent 2"]

    elif 10 <= age < 14:
        due_now += ["OPV 2", "Pentavalent 2", "PCV 2", "Rotavirus 2"]
        upcoming += ["OPV 3", "Pentavalent 3", "IPV"]

    elif 14 <= age < 9*1:
        due_now += ["OPV 3", "Pentavalent 3", "PCV 3", "IPV"]
        upcoming += ["Measles", "Yellow Fever", "Meningitis"]

    elif 9 <= age < 12:
        due_now += ["Measles", "Yellow Fever", "Meningococcal (MenA)"]
        upcoming += ["Measles (2nd dose)", "Vitamin A"]

    elif age >= 12:
        missed += [
            "Early childhood vaccines (BCG, OPV, Pentavalent)",
            "Measles (if not received)"
        ]

else:  # YEARS

    if 5 <= age < 9:
        due_now += ["MMR (if missed)", "Varicella (if missed)"]

    elif 9 <= age < 18:
        due_now += ["HPV", "Meningococcal"]
        upcoming += ["Td booster"]

    elif age >= 18:
        due_now += ["Td booster"]
        upcoming += ["MMR / HPV (if not previously vaccinated)"]

# -------------------------------
# OUTPUT CARDS
# -------------------------------
st.subheader("📋 Vaccine Guidance")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### ✅ Vaccines Due Now")
    if due_now:
        for v in set(due_now):
            st.markdown(f"- {v}")
    else:
        st.markdown("_No vaccines due right now_")

with col2:
    st.markdown("### ⏳ Upcoming Vaccines")
    if upcoming:
        for v in set(upcoming):
            st.markdown(f"- {v}")
    else:
        st.markdown("_No upcoming vaccines_")

with col3:
    st.markdown("### ⚠️ Possibly Missed Vaccines")
    if missed:
        for v in set(missed):
            st.markdown(f"- {v}")
    else:
        st.markdown("_None identified_")

# -------------------------------
# DISCLAIMER
# -------------------------------
st.divider()
st.caption(
    "⚠️ This tool provides general vaccine awareness based on UNICEF/NPHCDA schedules. "
    "Actual vaccination decisions should be made with a healthcare professional."
)
