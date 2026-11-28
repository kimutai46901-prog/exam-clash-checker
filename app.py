import streamlit as st
from clash_checker import load_exams, find_clashes

st.title("Exam Timetable Clash Checker")

exams = load_exams("exams.csv")
clashes = find_clashes(exams)

st.write(f"Exams loaded: {len(exams)}")

if not clashes:
    st.success("No clashes found.")
else:
    st.error(f"{len(clashes)} clash(es) found.")
    for c in clashes:
        st.write(f"{c['exam_a']} and {c['exam_b']} -> students: {', '.join(c['students'])}")