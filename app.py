# ==========================================================
# AI COMPLAINT PROCESSING SYSTEM
# Streamlit Dashboard
# ==========================================================

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.utils.config_loader import load_config
from src.workflow.orchestrator import ComplaintWorkflow
from src.utils.report_generator import ReportGenerator


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="AI Complaint Processing System",
    page_icon="📄",
    layout="wide"
)


# ==========================================================
# LOAD CONFIGURATION
# ==========================================================

config = load_config()

workflow = ComplaintWorkflow(
    config
)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def load_report():

    report_file = Path(
        config["paths"]["report_output"]
    )

    if not report_file.exists():
        return None

    if report_file.stat().st_size == 0:
        return None

    try:
        return pd.read_csv(
            report_file
        )

    except Exception:
        return None


def get_processed_documents():

    structured_dir = Path(
        config["paths"]["structured_data"]
    )

    if not structured_dir.exists():
        return []

    return sorted(
        [
            file.stem
            for file in structured_dir.glob(
                "*.json"
            )
        ]
    )


def load_json_file(path):

    if not path.exists():
        return None

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def load_text_file(path):

    if not path.exists():
        return None

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


# ==========================================================
# APPLICATION HEADER
# ==========================================================

st.title(
    "📄 AI Complaint Processing System"
)

st.markdown(
    """
### GenAI Powered Complaint & Case Processing Workflow

Upload documents and automatically:

✅ Extract structured complaint data

✅ Generate professional customer emails

✅ Generate management case summaries

✅ Reuse cached outputs

✅ Review processed results

✅ Analyze final consolidated reports
"""
)

st.divider()


# ==========================================================
# DOCUMENT UPLOAD SECTION
# ==========================================================

st.header(
    "📤 Upload Complaint Documents"
)

uploaded_files = st.file_uploader(
    "Upload one or more complaint files",
    type=["txt", "pdf", "docx"],
    accept_multiple_files=True
)

if uploaded_files:

    st.info(
        f"{len(uploaded_files)} document(s) selected"
    )

    if st.button(
        "🚀 Process Documents",
        use_container_width=True
    ):

        results = []

        data_dir = Path("data")

        data_dir.mkdir(
            exist_ok=True
        )

        progress_bar = st.progress(0)

        status_box = st.empty()

        for index, uploaded_file in enumerate(
            uploaded_files
        ):

            status_box.info(
                f"Processing: {uploaded_file.name}"
            )

            save_path = (
                data_dir /
                uploaded_file.name
            )

            with open(
                save_path,
                "wb"
            ) as file:

                file.write(
                    uploaded_file.getbuffer()
                )

            result = workflow.process_document(
                str(save_path)
            )

            if result:
                results.append(result)

            progress_bar.progress(
                (index + 1)
                /
                len(uploaded_files)
            )

        status_box.success(
            "Processing Completed"
        )

        st.session_state[
            "processing_results"
        ] = results


# ==========================================================
# DASHBOARD METRICS
# ==========================================================

report_df = load_report()

st.divider()

st.header(
    "📈 Dashboard Metrics"
)

if report_df is not None:

    total_cases = len(report_df)

    resolved_cases = len(

        report_df[
            report_df["status"]
            .astype(str)
            .str.lower()
            ==
            "resolved"
        ]
    )

    escalated_cases = len(

        report_df[
            report_df["escalation"]
            .astype(str)
            .str.lower()
            ==
            "true"
        ]
    )

    open_cases = (
        total_cases -
        resolved_cases
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Cases",
        total_cases
    )

    col2.metric(
        "Resolved Cases",
        resolved_cases
    )

    col3.metric(
        "Escalated Cases",
        escalated_cases
    )

    col4.metric(
        "Open Cases",
        open_cases
    )

else:

    st.info(
        "No batch report available. Click Generate / Refresh Report to generate final_report.csv."
    )


# ==========================================================
# FINAL REPORT TABLE & REPORT GENERATION
# ==========================================================

st.divider()

st.header("📋 Final Report Table")

st.markdown(
    """
Generate a consolidated report from previously
processed complaint documents.

Report generation uses existing structured data
and does not make additional LLM API calls.
"""
)

# ----------------------------------------------------------
# GENERATE REPORT BUTTON
# ----------------------------------------------------------

if st.button(
    "📊 Generate / Refresh Report",
    use_container_width=True
):

    with st.spinner("Generating consolidated report..."):

        report_generator = ReportGenerator(config)

        report_df = report_generator.generate()

        if report_df.empty:

            st.warning(
                "No valid structured complaint records found."
            )

        else:

            st.success(
                f"Report generated with {len(report_df)} cases."
            )


# ----------------------------------------------------------
# LOAD EXISTING REPORT
# ----------------------------------------------------------

report_df = load_report()

if report_df is not None and not report_df.empty:

    # ------------------------------------------------------
    # DISPLAY CSV TABLE
    # ------------------------------------------------------

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )

    # ------------------------------------------------------
    # DOWNLOAD REPORT
    # ------------------------------------------------------

    st.download_button(

        label="⬇ Download CSV Report",

        data=report_df.to_csv(
            index=False
        ).encode("utf-8"),

        file_name="final_report.csv",

        mime="text/csv",

        use_container_width=True
    )

else:

    st.info(
        "No report available. Click Generate / Refresh Report."
    )
# ==========================================================
# GENERATED DOCUMENTS
# ==========================================================

processed_documents = (
    get_processed_documents()
)

st.divider()

st.header(
    "📂 Generated Documents"
)

if processed_documents:

    selected_document = st.selectbox(
        "Select Processed Document",
        processed_documents
    )

    structured_file = (
        Path(
            config["paths"]["structured_data"]
        )
        /
        f"{selected_document}.json"
    )

    email_file = (
        Path(
            config["paths"]["email_output"]
        )
        /
        f"{selected_document}_email.txt"
    )

    summary_file = (
        Path(
            config["paths"]["summary_output"]
        )
        /
        f"{selected_document}_summary.txt"
    )

    # ======================================================
    # STRUCTURED DATA
    # ======================================================

    st.subheader(
        "📊 Structured Data"
    )

    structured_data = (
        load_json_file(
            structured_file
        )
    )

    if structured_data:

        st.json(
            structured_data
        )

    # ======================================================
    # CUSTOMER EMAIL
    # ======================================================

    st.divider()

    st.header(
        "📧 Customer Email"
    )

    email_content = (
        load_text_file(
            email_file
        )
    )

    if email_content:

        st.text_area(
            "Generated Customer Email",
            value=email_content,
            height=300
        )

    # ======================================================
    # INTERNAL SUMMARY
    # ======================================================

    st.divider()

    st.header(
        "📝 Internal Summary"
    )

    summary_content = (
        load_text_file(
            summary_file
        )
    )

    if summary_content:

        st.text_area(
            "Generated Internal Summary",
            value=summary_content,
            height=300
        )

else:

    st.info(
        "No processed documents available."
    )


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.header(
        "⚙️ Configuration"
    )

    st.write(
        f"Project: {config['project']['name']}"
    )

    st.subheader(
        "Extraction Model"
    )

    st.code(
        config["tasks"]["extraction"]["model"]
    )

    st.subheader(
        "Email Model"
    )

    st.code(
        config["tasks"]["email_generation"]["model"]
    )

    st.subheader(
        "Summary Model"
    )

    st.code(
        config["tasks"]["summary_generation"]["model"]
    )

    st.subheader(
        "Cache"
    )

    st.write(
        f"Enabled: {config['cache']['enabled']}"
    )