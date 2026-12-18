import streamlit as st

st.set_page_config(page_title="Student Grade Manager", layout="centered")
st.title("Student Grade Manager")


def get_grade(mark: float) -> str:
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"


if "students" not in st.session_state:
    st.session_state.students = []

with st.form("add_student_form", clear_on_submit=True):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100, step=1)
    submitted = st.form_submit_button("Add")

    if submitted:
        clean_name = name.strip()
        if not clean_name:
            st.error("Please enter a student name.")
        elif mark < 0 or mark > 100:
            st.error("Mark must be between 0 and 100.")
        else:
            st.session_state.students.append(
                {
                    "Name": clean_name,
                    "Mark": int(mark),
                    "Grade": get_grade(mark),
                }
            )
            st.success(f"Added {clean_name}.")

if st.session_state.students:
    st.subheader("Results")
    st.table(st.session_state.students)
    marks = [row["Mark"] for row in st.session_state.students]
    col1, col2, col3 = st.columns(3)
    col1.metric("Average", f"{sum(marks) / len(marks):.1f}")
    col2.metric("Highest", max(marks))
    col3.metric("Lowest", min(marks))
else:
    st.info("Add at least one student to see the table and class metrics.")