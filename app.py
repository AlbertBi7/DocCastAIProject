import streamlit as st
from core.input_handler import get_text_from_input
from core.summarizer import summarize_text
from core.script_generator import generate_podcast_script
from tts.engine import piper_tts

st.set_page_config(
    page_title="DocCast AI",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"About": "DocCast AI - Convert documents to podcasts"}
)

def reset_app():
    keys_to_clear = [
        "text",
        "summary",
        "script",
        "messages",
        "audio_path",
        "preview_audio"
    ]

    for key in keys_to_clear:
        if key in st.session_state:
            del st.session_state[key]

    st.rerun()

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        margin-bottom: 30px;
    }
    .step-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin-bottom: 20px;
        border-left: 5px solid #3b82f6;
    }
    .step-active {
        border-left-color: #10b981;
        background-color: #ecfdf5;
    }
    .step-disabled {
        opacity: 0.6;
        border-left-color: #d1d5db;
    }
    .progress-container {
        display: flex;
        justify-content: space-between;
        margin-bottom: 30px;
        gap: 10px;
    }
    .progress-item {
        flex: 1;
        text-align: center;
        padding: 10px;
        border-radius: 8px;
        background-color: #e5e7eb;
        font-weight: 500;
    }
    .progress-item.active {
        background-color: #3b82f6;
        color: white;
    }
    .progress-item.completed {
        background-color: #10b981;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
state_defaults = {
    "text": "",
    "summary": "",
    "script": "",
    "messages": [],
    "current_step": 1
}
for key, default in state_defaults.items():
    if key not in st.session_state:
        st.session_state[key] = default

# Header
st.markdown("""
    <div class="main-header">
        <h1>🎙️ DocCast AI</h1>
        <p style="font-size: 18px; color: #666;">Transform documents into engaging podcast scripts</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.subheader("📊 Processing Log")
    
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Reset", use_container_width=True):
            reset_app()

    with col2:
        if st.button("Clear Log", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    
    if st.session_state.messages:
        st.divider()
        for msg in st.session_state.messages[-15:]:
            st.caption(msg)
    else:
        st.info("No activity yet. Upload a PDF to get started!")






# Main content area
st.subheader("📁 Step 1: Upload & Extract", divider="blue")

col1, col2 = st.columns([2, 1])
with col1:
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type="pdf",
        help="Upload a PDF document to extract text and convert to podcast"
    )

with col2:
    st.metric("Characters Extracted", len(st.session_state.text))

# STEP 1: Extract Text
if uploaded_file:
    extract_col1, extract_col2 = st.columns([3, 1])
    
    with extract_col2:
        extract_btn = st.button(
            "🚀 Extract Text",
            use_container_width=True,
            type="primary",
            key="extract_btn"
        )
    
    if extract_btn:
        try:
            with st.spinner("📄 Extracting text from PDF..."):
                st.session_state.text = get_text_from_input(uploaded_file)
                st.session_state.current_step = 2
                st.session_state.messages.append(
                    f"✅ Extracted {len(st.session_state.text)} characters"
                )
                st.success(f"✅ Successfully extracted {len(st.session_state.text)} characters")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.session_state.messages.append(f"❌ Extraction failed: {str(e)}")
    
    # Show extracted text preview
    if st.session_state.text:
        with st.expander("👁️ Preview Extracted Text"):
            st.text_area(
                "Text Preview",
                st.session_state.text[:2000] + ("..." if len(st.session_state.text) > 2000 else ""),
                height=150,
                disabled=True,
                label_visibility="collapsed"
            )

# STEP 2: Summarize Text
if st.session_state.text:
    st.subheader("📝 Step 2: Generate Summary", divider="blue")
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col2:
        st.metric("Original Length", f"{len(st.session_state.text)} chars")
    with col3:
        st.metric("Summary Length", f"{len(st.session_state.summary)} chars" if st.session_state.summary else "—")
    
    summarize_col1, summarize_col2 = st.columns([3, 1])
    with summarize_col2:
        summarize_btn = st.button(
            "✨ Summarize",
            use_container_width=True,
            type="primary",
            key="summarize_btn"
        )
    
    if summarize_btn:
        try:
            with st.spinner("📚 Generating summary..."):
                st.session_state.summary = summarize_text(st.session_state.text[:5000])
                st.session_state.current_step = 3
                st.session_state.messages.append(
                    f"✅ Summary created ({len(st.session_state.summary)} chars)"
                )
                st.success(f"✅ Summary created ({len(st.session_state.summary)} characters)")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.session_state.messages.append(f"❌ Summarization failed: {str(e)}")
    
    # Show summary
    if st.session_state.summary:
        with st.expander("👁️ View Summary"):
            st.write(st.session_state.summary)

# STEP 3: Generate Podcast Script
if st.session_state.summary:
    st.subheader("🎬 Step 3: Generate Podcast Script", divider="blue")
    
    script_col1, script_col2 = st.columns([3, 1])
    with script_col2:
        script_btn = st.button(
            "🎙️ Generate Script",
            use_container_width=True,
            type="primary",
            key="script_btn"
        )
    
    if script_btn:
        try:
            with st.spinner("🔄 Calling Gemini API for script generation..."):
                st.session_state.script = generate_podcast_script(st.session_state.summary)
                st.session_state.current_step = 4
                st.session_state.messages.append(
                    f"✅ Script created ({len(st.session_state.script)} chars)"
                )
                st.success(f"✅ Podcast script generated ({len(st.session_state.script)} characters)")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.session_state.messages.append(f"❌ Script generation failed: {str(e)}")
    
    # Show script
    if st.session_state.script:
        with st.expander("👁️ View Script", expanded=True):
            st.text_area(
                "Podcast Script",
                st.session_state.script,
                height=250,
                disabled=True,
                label_visibility="collapsed"
            )

# STEP 4: Convert to Audio
if st.session_state.script:
    st.subheader("🎧 Step 4: Generate Audio", divider="blue")
    
    audio_col1, audio_col2 = st.columns(2, gap="medium")
    
    with audio_col1:
        st.write("**Preview Audio** - First 500 characters")
        if st.button(
            "▶️ Generate Preview",
            use_container_width=True,
            key="preview_btn"
        ):
            try:
                with st.spinner("🎵 Generating preview audio..."):
                    preview_file = piper_tts(st.session_state.script[:500], "preview.wav")
                    st.audio(preview_file, format="audio/wav")
                    st.success("✅ Preview audio ready!")
                    st.session_state.messages.append("✅ Preview audio generated")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.session_state.messages.append(f"❌ Preview audio failed: {str(e)}")
    
    with audio_col2:
        st.write("**Full Podcast** - Complete script")
        if st.button(
            "▶️ Generate Full Audio",
            use_container_width=True,
            type="primary",
            key="final_btn"
        ):
            try:
                with st.spinner("🎵 Generating full podcast audio..."):
                    final_file = piper_tts(st.session_state.script, "final_podcast.wav")
                    st.audio(final_file, format="audio/wav")
                    st.success("✅ Full podcast audio generated!")
                    st.session_state.messages.append("✅ Final audio generated")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.session_state.messages.append(f"❌ Final audio generation failed: {str(e)}")

# Footer
st.divider()
st.markdown(
    "<div style='text-align: center; color: #999; font-size: 12px;'>"
    "DocCast AI • Convert any document into a professional podcast"
    "</div>",
    unsafe_allow_html=True
)