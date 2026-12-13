import streamlit as st

def get_grade(mark):
    if mark >= 90: return "A"
    if mark >= 80: return "B"
    if mark >= 70: return "C"
    if mark >= 60: return "D"
    return "E"

st.title("Student Grade Manager")

if "students" not in st.session_state:
    st.session_state.students = []

with st.form("add", clear_on_submit=True):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100, step=1)
    if st.form_submit_button("Add"):
        if not name.strip():
            st.error("Name can't be empty.")
        else:
            st.session_state.students.append({"Name": name.strip(), "Mark": mark})

if st.session_state.students:
    rows = [{**s, "Grade": get_grade(s["Mark"])} for s in st.session_state.students]
    st.table(rows)
    marks = [s["Mark"] for s in st.session_state.students]
    c1, c2, c3 = st.columns(3)
    c1.metric("Average", f"{sum(marks)/len(marks):.1f}")
    c2.metric("Highest", max(marks))
    c3.metric("Lowest", min(marks))