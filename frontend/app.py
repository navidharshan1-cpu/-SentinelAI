import sys
import tempfile
from pathlib import Path

import streamlit as st

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from rag.document_processor.loader import load_pdf
from rag.embeddings.embedder import TextEmbedder
from rag.retriever.retriever import DocumentRetriever

from backend.llm.rag_assistant import answer_question
from backend.risk_analysis.risk_scorer import analyze_risk
from backend.reporting.report_generator import generate_report


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SentinelAI | Intelligence Platform",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263449;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 0;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 25px;
}

.metric-card {
    background-color: #172337;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263449;
    min-height: 115px;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
}

.metric-value {
    color: #38bdf8;
    font-size: 28px;
    font-weight: bold;
}

.section-title {
    color: #38bdf8;
    font-size: 22px;
    font-weight: 700;
    margin-top: 25px;
}

.status-box {
    background-color: #172337;
    padding: 15px;
    border-radius: 10px;
    border-left: 4px solid #38bdf8;
    margin-bottom: 10px;
}

div[data-testid="stFileUploader"] {
    background-color: #172337;
    border-radius: 10px;
    padding: 12px;
}

.stButton > button {
    background-color: #0284c7;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #0369a1;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD EMBEDDING MODEL
# --------------------------------------------------

@st.cache_resource
def load_embedder():

    return TextEmbedder()


# --------------------------------------------------
# DOCUMENT PROCESSING
# --------------------------------------------------

def process_document(uploaded_file):

    with tempfile.TemporaryDirectory() as temp_dir:

        pdf_path = Path(temp_dir) / uploaded_file.name

        with open(pdf_path, "wb") as file:
            file.write(uploaded_file.getvalue())

        # Load PDF
        document = load_pdf(pdf_path)

        # Split PDF into passages
        chunk_size = 500
        overlap = 100

        chunks = []

        for page in document["pages"]:

            page_text = page["text"]

            for i in range(
                0,
                len(page_text),
                chunk_size - overlap
            ):

                chunk_text = page_text[
                    i:i + chunk_size
                ]

                if chunk_text.strip():

                    chunks.append({
                        "filename": uploaded_file.name,
                        "page_number": page["page_number"],
                        "text": chunk_text
                    })

        if not chunks:
            raise ValueError(
                "No readable text was extracted from this PDF."
            )

        # Load embedding model
        embedder = load_embedder()

        # Index passages
        retriever = DocumentRetriever(embedder)

        retriever.add_documents(chunks)

        return document, chunks, retriever


# --------------------------------------------------
# RUN INTELLIGENCE ANALYSIS
# --------------------------------------------------

def run_analysis(uploaded_file, question):

    document, chunks, retriever = process_document(
        uploaded_file
    )

    # Retrieve relevant evidence
    evidence = retriever.search(
        question,
        top_k=5
    )

    # Generate LLM response
    result = answer_question(
        question,
        evidence
    )

    # Detect risk indicators
    risk_result = analyze_risk(
        document["text"] + "\n" + result["answer"]
    )

    # Generate report
    report_data = {
        **result,
        "risk_analysis": risk_result
    }

    report_path = generate_report(report_data)

    return {
        "document": document,
        "chunks": chunks,
        "evidence": evidence,
        "answer": result["answer"],
        "verification": result["verification"],
        "risk_analysis": risk_result,
        "report_path": report_path
    }


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 🛡️ SentinelAI")

    st.caption("Autonomous Intelligence & Risk Analysis")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Document Analysis",
            "Evidence Explorer",
            "Claim Verification",
            "About"
        ]
    )

    st.divider()

    st.markdown("### System Components")

    st.success("PDF Processing")
    st.success("BERT Embeddings")
    st.success("Semantic Retrieval")
    st.success("Local LLM Integration")
    st.success("NLI Verification")
    st.success("Risk Indicators")

    st.divider()

    st.caption("SentinelAI | Portfolio Prototype")


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">SENTINELAI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Autonomous Intelligence & Risk Analysis Platform'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">System Overview</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Analyze cybersecurity reports, retrieve supporting "
        "evidence, identify potential risk indicators and "
        "generate intelligence reports."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">AI Analysis</div>
            <div class="metric-value">Enabled</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Evidence Retrieval</div>
            <div class="metric-value">Enabled</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Claim Verification</div>
            <div class="metric-value">Enabled</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Platform Capabilities</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="status-box">
        <b>📄 Document Intelligence</b><br>
        Extract and process cybersecurity PDF reports.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="status-box">
        <b>🧠 AI-Powered Analysis</b><br>
        Generate evidence-based responses using a local LLM.
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="status-box">
        <b>🔍 Evidence Retrieval</b><br>
        Retrieve relevant passages using semantic similarity.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="status-box">
        <b>⚠️ Risk Indicators</b><br>
        Identify predefined cybersecurity risk keywords.
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "To begin an analysis, open Document Analysis "
        "from the sidebar."
    )


# --------------------------------------------------
# DOCUMENT ANALYSIS PAGE
# --------------------------------------------------

elif page == "Document Analysis":

    st.markdown(
        '<div class="section-title">Cybersecurity Document Analysis</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload a cybersecurity PDF report",
        type=["pdf"]
    )

    question = st.text_area(
        "Enter your intelligence research question",
        value=(
            "What cybersecurity vulnerabilities, incidents "
            "and recommendations are discussed in this report?"
        ),
        height=100
    )

    if st.button("🚀 Run SentinelAI Analysis"):

        if uploaded_file is None:

            st.error("Please upload a PDF document.")

        elif not question.strip():

            st.error("Please enter a research question.")

        else:

            try:

                with st.spinner(
                    "SentinelAI is processing your document..."
                ):

                    result = run_analysis(
                        uploaded_file,
                        question
                    )

                    st.session_state["analysis_result"] = result

                st.success("Analysis completed successfully!")

            except Exception as error:

                st.error(
                    f"Analysis failed: {str(error)}"
                )

    # Display previous analysis
    result = st.session_state.get("analysis_result")

    if result:

        st.divider()

        st.markdown("### 🧠 Intelligence Analysis")

        st.markdown(result["answer"])

        st.divider()

        st.markdown("### ⚠️ Risk Indicators")

        risk_data = result["risk_analysis"]

        st.write(risk_data["risk_level"])

        if risk_data["detected_risks"]:

            for risk in risk_data["detected_risks"]:

                st.warning(
                    f"{risk['category']}: "
                    f"{', '.join(risk['matched_keywords'])}"
                )

        else:

            st.success("No listed indicators detected.")

        st.divider()

        st.markdown("### 📊 Analysis Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "PDF Pages",
            result["document"]["total_pages"]
        )

        col2.metric(
            "Indexed Passages",
            len(result["chunks"])
        )

        col3.metric(
            "Retrieved Passages",
            len(result["evidence"])
        )

        report_path = Path(result["report_path"])

        if report_path.exists():

            with open(report_path, "rb") as file:

                st.download_button(
                    "⬇️ Download Intelligence Report",
                    data=file.read(),
                    file_name=report_path.name,
                    mime="text/plain"
                )


# --------------------------------------------------
# EVIDENCE EXPLORER
# --------------------------------------------------

elif page == "Evidence Explorer":

    st.markdown(
        '<div class="section-title">Supporting Evidence Explorer</div>',
        unsafe_allow_html=True
    )

    result = st.session_state.get("analysis_result")

    if result:

        for index, passage in enumerate(
            result["evidence"],
            start=1
        ):

            with st.expander(
                f"Passage {index} | "
                f"Page {passage['page_number']} | "
                f"Similarity {passage['similarity']:.3f}"
            ):

                st.write(
                    "**Source:**",
                    passage["filename"]
                )

                st.write(
                    "**Page:**",
                    passage["page_number"]
                )

                st.write(passage["text"])

    else:

        st.info("Run a document analysis to view evidence.")


# --------------------------------------------------
# CLAIM VERIFICATION
# --------------------------------------------------

elif page == "Claim Verification":

    st.markdown(
        '<div class="section-title">NLI Claim Verification</div>',
        unsafe_allow_html=True
    )

    result = st.session_state.get("analysis_result")

    if result:

        verification = result["verification"]

        if verification:

            for index, item in enumerate(
                verification,
                start=1
            ):

                with st.expander(
                    f"Claim {index}: {item['status']}"
                ):

                    st.write(item["claim"])

                    st.metric(
                        "Entailment Score",
                        item["entailment_score"]
                    )

                    st.metric(
                        "Contradiction Score",
                        item["contradiction_score"]
                    )

                    st.metric(
                        "Neutral Score",
                        item["neutral_score"]
                    )

                    st.write(
                        "**Source:**",
                        item["source"]
                    )

                    st.write(
                        "**Page:**",
                        item["page_number"]
                    )

        else:

            st.info("No claims were extracted for verification.")

        st.warning(
            "NLI scores are model estimates, not proof of factual "
            "correctness. Human review is recommended."
        )

    else:

        st.info("Run a document analysis to view verification results.")


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.markdown(
        '<div class="section-title">About SentinelAI</div>',
        unsafe_allow_html=True
    )

    st.write("""
    SentinelAI is an AI-powered cybersecurity intelligence
    analysis prototype.

    It combines document processing, transformer-based semantic
    retrieval, local LLM generation, NLI-based claim verification
    and rule-based risk indicators.

    **Technology Stack**

    - Python
    - Streamlit
    - BERT embeddings
    - Sentence Transformers
    - Llama 3.2 through Ollama
    - PyTorch
    - Hugging Face Transformers
    - Scikit-learn
    - PyPDF
    """)

    st.warning(
        "SentinelAI is a research and portfolio prototype. "
        "It is not a validated security monitoring or incident "
        "response system."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SentinelAI | Autonomous Intelligence & Risk Analysis Platform"
)