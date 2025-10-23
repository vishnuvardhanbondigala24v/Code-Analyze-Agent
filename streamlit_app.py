import streamlit as st
from app.detect_language import detect_language
from app.analyzers import python_analyzer, java_analyzer, cpp_analyzer
from app.explainer import python_explainer, java_explainer, cpp_explainer
from app.fixer import python_fixer, java_fixer, cpp_fixer
from app.qna import python_qna

st.set_page_config(page_title="CodeAnalyzeAgent", layout="wide", page_icon="🛠️")

# Custom styling
st.markdown("""
    <style>
        body, .main {
            background-color: #f2f2f2;
            color: #1c1c1c;
        }
        .title {
            font-size: 2.5em;
            font-weight: bold;
            color: #1c1c1c;
        }
        .subtitle {
            font-size: 1.2em;
            color: #333;
            margin-bottom: 20px;
        }
        .section-title {
            font-size: 1.5em;
            margin-top: 30px;
            color: #1c1c1c;
        }
        .error-box {
            background-color: #ffe6e6;
            padding: 10px;
            border-radius: 5px;
            color: #990000;
        }
        .suggestion-box {
            background-color: #e0f7fa;
            padding: 10px;
            border-radius: 5px;
            color: #004d4d;
        }
        .code-box {
            background-color: #e6e6e6;
            padding: 10px;
            border-radius: 5px;
            font-family: monospace;
            color: #1c1c1c;
        }
        .qa-box {
            background-color: #fff3e0;
            padding: 10px;
            border-radius: 5px;
            color: #4e342e;
        }
        textarea, input, .stTextInput > div > div {
            background-color: #f9f9f9 !important;
            color: #1c1c1c !important;
        }
        .stButton button {
            background-color: #1c1c1c;
            color: #f2f2f2;
            border-radius: 5px;
        }
    </style>
    <div class="title">🛠️CodeAnalyzeAgent</div>
    <div class="subtitle">Paste your Python, Java, or C++ code below to detect errors, get explanations, and see fixes.</div>
""", unsafe_allow_html=True)

# Sidebar summary
with st.sidebar:
    st.markdown("## 🧾 Summary Panel")
    st.markdown("Track your code analysis below 👇")

    if "analysis_done" in st.session_state and st.session_state.analysis_done:
        st.markdown(f"**Language:** `{st.session_state.language}`")
        st.markdown(f"**Errors found:** `{len(st.session_state.errors)}`")
        st.markdown("✅ Explanation generated" if st.session_state.explained else "❌ No explanation")
        st.markdown("✅ Suggestions available" if st.session_state.suggested else "❌ No suggestions")
        st.markdown("✅ Fixed code ready" if st.session_state.fixed else "❌ No fix generated")
        st.markdown("---")
        st.markdown("💬 Use the Q&A box below to ask about your code.")
    else:
        st.markdown("Paste your code and click **Analyze** to begin.")

# Preserve code input
if "code_input" not in st.session_state:
    st.session_state.code_input = ""

st.session_state.code_input = st.text_area(
    "Paste your code here",
    value=st.session_state.code_input,
    height=300,
    placeholder="def add(x, y): return x + y"
)

if st.button("🔍 Analyze Code"):
    code = st.session_state.code_input
    if not code.strip():
        st.warning("Please paste some code first.")
    else:
        lang = detect_language(code)
        st.markdown(f"<div class='section-title'>🔍 Detected Language: <code>{lang}</code></div>", unsafe_allow_html=True)

        errors, explanation, suggestions, fixed = [], [], [], ""

        if lang == "python":
            errors = python_analyzer.detect_errors(code)
            suggestions = python_fixer.suggest_fixes(code)
            fixed = python_fixer.auto_fix(code)

            if not errors:
                try:
                    explanation = python_explainer.explain(code)
                except Exception:
                    explanation = ["Code explanation skipped due to parsing error."]
        elif lang == "java":
            errors = java_analyzer.detect_errors(code)
            explanation = java_explainer.explain(code)
            suggestions = java_fixer.suggest_fixes(code)
            fixed = java_fixer.auto_fix(code)
        elif lang == "cpp":
            errors = cpp_analyzer.detect_errors(code)
            explanation = cpp_explainer.explain(code)
            suggestions = cpp_fixer.suggest_fixes(code)
            fixed = cpp_fixer.auto_fix(code)
        else:
            st.error("Unsupported language.")
            st.stop()

        # Track state for sidebar
        st.session_state.analysis_done = True
        st.session_state.language = lang
        st.session_state.errors = errors
        st.session_state.explained = bool(explanation)
        st.session_state.suggested = bool(suggestions)
        st.session_state.fixed = bool(fixed.strip())

        with st.container():
            st.markdown("<div class='section-title'>⚠️ Errors</div>", unsafe_allow_html=True)
            if errors:
                for e in errors:
                    st.markdown(f"<div class='error-box'>• {e}</div>", unsafe_allow_html=True)
            else:
                st.success("No syntax or runtime errors detected.")

        with st.container():
            st.markdown("<div class='section-title'>📘 Explanation</div>", unsafe_allow_html=True)
            for e in explanation:
                st.write(f"• {e}")

        with st.container():
            st.markdown("<div class='section-title'>💡 Suggestions</div>", unsafe_allow_html=True)
            for s in suggestions:
                st.markdown(f"<div class='suggestion-box'>• {s}</div>", unsafe_allow_html=True)

        with st.container():
            st.markdown("<div class='section-title'>✅ Fixed Code</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='code-box'><pre>{fixed}</pre></div>", unsafe_allow_html=True)

# Q&A Module
with st.container():
    st.markdown("<div class='section-title'>🧠 Ask a Question About Your Code</div>", unsafe_allow_html=True)
    with st.form("qa_form"):
        user_question = st.text_input("Ask something like 'What does calculate_area do?'")
        submitted = st.form_submit_button("💬 Ask")

    if submitted and user_question:
        try:
            answer = python_qna.answer_question(st.session_state.code_input, user_question)
            st.markdown(f"<div class='qa-box'>💬 {answer}</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Q&A module failed: {e}")
