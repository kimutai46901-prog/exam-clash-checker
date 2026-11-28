import io
import streamlit as st
from clash_checker import read_exams, find_clashes, explain_clash, TimetableError

st.title("Exam Timetable Clash Checker")

uploaded = st.file_uploader("Upload your exam timetable (CSV file)", type="csv")

if uploaded is None:
    st.info("Upload a CSV file with the columns: code, date, start, end, students. "
            "Separate students with ; (semicolon).")
else:
    text = uploaded.getvalue().decode("utf-8-sig")
    try:
        exams = read_exams(io.StringIO(text, newline=""))
    except TimetableError as error:
        st.error(f"Problem with your file: {error}")
        st.stop()

    clashes = find_clashes(exams)

    st.write(f"Exams loaded: {len(exams)}")

    if not clashes:
        st.success("No clashes found.")
    else:
        st.error(f"{len(clashes)} clash(es) found.")
        for c in clashes:
            st.warning(explain_clash(c))