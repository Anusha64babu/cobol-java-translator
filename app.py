import streamlit as st

st.set_page_config(page_title="COBOL to Java Translator", page_icon="💻", layout="wide")

st.title("💻 COBOL to Java Code Translator")
st.caption("Frontend demo for legacy code modernization")

st.sidebar.header("Settings")
translation_mode = st.sidebar.selectbox(
    "Translation Mode",
    ["Basic Conversion", "Refactor + Comments", "Enterprise Documentation"]
)
show_explanation = st.sidebar.checkbox("Show Explanation Panel", value=True)

st.subheader("Input COBOL Code")
cobol_code = st.text_area(
    "Paste COBOL code here",
    height=300,
    placeholder="IDENTIFICATION DIVISION.\nPROGRAM-ID. SAMPLE.\n..."
)

col1, col2 = st.columns(2)

with col1:
    if st.button("Translate to Java", use_container_width=True):
        st.session_state["java_output"] = """public class SampleProgram {
    public static void main(String[] args) {
        System.out.println("Translated Java code will appear here.");
    }
}"""
        st.session_state["summary"] = """
- COBOL sections identified
- Variables mapped to Java-style structure
- Comments and documentation placeholders added
"""

with col2:
    if st.button("Clear", use_container_width=True):
        st.session_state["java_output"] = ""
        st.session_state["summary"] = ""

st.subheader("Generated Java Code")
java_output = st.session_state.get("java_output", "")
st.code(java_output if java_output else "// Java output will appear here", language="java")

if show_explanation:
    st.subheader("Translation Notes")
    summary = st.session_state.get("summary", "")
    st.markdown(summary if summary else "Translation notes will appear here.")

st.subheader("Architecture Preview")
st.info(
    "Later backend integration can connect this UI to Claude API / Hugging Face / custom Python translation pipeline."
)

st.download_button(
    "Download Java Output",
    data=java_output if java_output else "",
    file_name="translated_code.java",
    mime="text/plain"
)