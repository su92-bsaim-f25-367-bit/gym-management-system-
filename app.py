import streamlit as st
import pandas as pd
from datetime import date
from services.member_service import MemberService
from services.attendance_service import AttendanceService
from services.payment_service import PaymentService
from utils.file_handler import FileHandler

st.set_page_config(page_title="FITFORGE | Gym Management", page_icon="🏋️", layout="wide")

members_api = MemberService()
attendance_api = AttendanceService()
payments_api = PaymentService()

st.markdown("""
<style>
.stApp {background: #10151c;}
[data-testid="stMetric"] {background: #1b2633; padding: 16px; border-radius: 12px;}
h1, h2, h3 {color: #f4f7fb;}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🏋️ FITFORGE")
st.sidebar.caption("Smart Gym Management System")
page = st.sidebar.radio("Navigation", [
    "Dashboard", "Members", "Attendance", "Payments", "Trainers", "Workout Plans"
])

members = members_api.all()
payments = payments_api.all()
attendance = attendance_api.all()

if page == "Dashboard":
    st.title("FITFORGE Dashboard")
    st.caption("A clear snapshot of your gym operations.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Registered members", len(members))
    c2.metric("Attendance records", len(attendance))
    c3.metric("Total revenue", f"Rs. {sum(float(p.get('amount', 0)) for p in payments):,.0f}")
    st.subheader("Recent members")
    st.dataframe(pd.DataFrame(members).tail(8), use_container_width=True) if members else st.info("No members registered yet.")
    st.subheader("Recent payments")
    st.dataframe(pd.DataFrame(payments).tail(8), use_container_width=True) if payments else st.info("No payments recorded yet.")

elif page == "Members":
    st.title("Member Management")
    with st.form("member_form", clear_on_submit=True):
        name = st.text_input("Full name")
        phone = st.text_input("Phone number")
        email = st.text_input("Email")
        goal = st.selectbox("Fitness goal", ["Muscle gain", "Weight loss", "General fitness", "Strength"])
        plan = st.selectbox("Membership plan", ["Monthly", "Quarterly", "Yearly"])
        join_date = st.date_input("Joining date", value=date.today())
        submitted = st.form_submit_button("Register member")
    if submitted:
        if not name.strip() or not phone.strip():
            st.error("Name and phone number are required.")
        else:
            member_id = members_api.add(name.strip(), phone.strip(), email.strip(), goal, plan, join_date.isoformat())
            st.success(f"Member registered successfully. ID: {member_id}")
            st.rerun()
    st.subheader("Member directory")
    st.dataframe(pd.DataFrame(members_api.all()), use_container_width=True) if members_api.all() else st.info("No members yet.")

elif page == "Attendance":
    st.title("Attendance Check-in")
    current_members = members_api.all()
    if current_members:
        options = {f"{m['person_id']} — {m['name']}": m["person_id"] for m in current_members}
        selected = st.selectbox("Select member", list(options))
        if st.button("Record check-in", type="primary"):
            attendance_api.check_in(options[selected])
            st.success("Attendance recorded.")
            st.rerun()
    else:
        st.info("Register a member before recording attendance.")
    st.subheader("Attendance history")
    records = attendance_api.all()
    st.dataframe(pd.DataFrame(records), use_container_width=True) if records else st.info("No attendance records yet.")

elif page == "Payments":
    st.title("Payment Management")
    current_members = members_api.all()
    if current_members:
        options = {f"{m['person_id']} — {m['name']}": m["person_id"] for m in current_members}
        with st.form("payment_form"):
            selected = st.selectbox("Member", list(options))
            amount = st.number_input("Amount (PKR)", min_value=1.0, step=500.0)
            method = st.selectbox("Payment method", ["Cash", "Bank transfer", "Card", "Online"])
            submitted = st.form_submit_button("Save payment")
        if submitted:
            payment_id = payments_api.add(options[selected], amount, method)
            st.success(f"Payment saved: {payment_id}")
            st.rerun()
    else:
        st.info("Register a member before recording a payment.")
    st.subheader("Payment history")
    st.dataframe(pd.DataFrame(payments_api.all()), use_container_width=True) if payments_api.all() else st.info("No payments yet.")

elif page == "Trainers":
    st.title("Trainer Directory")
    trainers = FileHandler.load("trainers.json")
    with st.form("trainer_form", clear_on_submit=True):
        name = st.text_input("Trainer name")
        phone = st.text_input("Phone number")
        email = st.text_input("Email")
        specialization = st.selectbox("Specialization", ["Strength training", "Bodybuilding", "Weight loss", "Cardio", "General"])
        submitted = st.form_submit_button("Add trainer")
    if submitted:
        if name.strip() and phone.strip():
            trainer_id = f"T{len(trainers)+1:04d}"
            trainers.append({"person_id": trainer_id, "name": name.strip(), "phone": phone.strip(),
                             "email": email.strip(), "specialization": specialization, "role": "Trainer"})
            FileHandler.save("trainers.json", trainers)
            st.success(f"Trainer added: {trainer_id}")
            st.rerun()
        else:
            st.error("Trainer name and phone are required.")
    st.dataframe(pd.DataFrame(FileHandler.load("trainers.json")), use_container_width=True) if FileHandler.load("trainers.json") else st.info("No trainers added yet.")

elif page == "Workout Plans":
    st.title("Workout Plan Manager")
    current_members = members_api.all()
    if current_members:
        options = {f"{m['person_id']} — {m['name']}": m["person_id"] for m in current_members}
        with st.form("workout_form", clear_on_submit=True):
            selected = st.selectbox("Member", list(options))
            title = st.text_input("Plan title", placeholder="e.g. Beginner Strength — 3 days")
            details = st.text_area("Workout details", placeholder="Day 1: Upper body ...")
            submitted = st.form_submit_button("Save workout plan")
        if submitted:
            plans = FileHandler.load("workouts.json")
            plan_id = f"W{len(plans)+1:04d}"
            plans.append({"plan_id": plan_id, "member_id": options[selected],
                          "title": title.strip(), "details": details.strip()})
            FileHandler.save("workouts.json", plans)
            st.success(f"Workout plan saved: {plan_id}")
            st.rerun()
    else:
        st.info("Register a member before creating a workout plan.")
    plans = FileHandler.load("workouts.json")
    st.subheader("Saved plans")
    st.dataframe(pd.DataFrame(plans), use_container_width=True) if plans else st.info("No workout plans yet.")
