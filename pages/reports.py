import streamlit as st
from pages.dashboard import filtered_df
from utils.report_generator import generate_excel_report, generate_pdf_report

st.markdown("### 📑 Export Reports")

if filtered_df is not None and not filtered_df.empty:
    excel_file = generate_excel_report(filtered_df)
    st.download_button(
        label="📘 Download Excel Report",
        data=excel_file,
        file_name="report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

    pdf_file = generate_pdf_report(filtered_df)
    st.download_button(
        label="📄 Download PDF Summary",
        data=pdf_file,
        file_name="report.pdf",
        mime="application/pdf",
    )
else:
    st.info("Load some data before generating a report.")
