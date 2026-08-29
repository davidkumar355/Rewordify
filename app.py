import os
import streamlit as st
from dotenv import load_dotenv
from Rewodify import RewordifyAI

# Load environment variables
load_dotenv()

# Streamlit Page Configuration
st.set_page_config(
    page_title="Rewordify AI - Intelligent Text Transformation",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium Custom CSS Styling
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main-title {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 2.5rem;
        background: linear-gradient(135deg, #6366F1 0%, #A855F7 50%, #EC4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }

    .sub-title {
        font-size: 1.1rem;
        color: #64748B;
        margin-bottom: 1.5rem;
    }

    .stButton>button {
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
        color: white;
        font-weight: 600;
        font-size: 1rem;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 14px 0 rgba(99, 102, 241, 0.39);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px 0 rgba(99, 102, 241, 0.55);
        background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    }

    .metric-card {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }

    .metric-value {
        font-family: 'Outfit', sans-serif;
        font-size: 1.5rem;
        font-weight: 700;
        color: #8B5CF6;
    }

    .metric-label {
        font-size: 0.85rem;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .badge-info {
        background-color: #EEF2FF;
        color: #4F46E5;
        padding: 0.25rem 0.6rem;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    .output-box {
        background-color: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 1.25rem;
        font-size: 1rem;
        line-height: 1.6;
        color: #F8FAFC;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Preset Examples for Quick Testing
EXAMPLES = {
    "Select an example...": "",
    "📧 Informal Email": (
        "hey john, just wanted to check in on the project stuff. we are kinda behind schedule because "
        "the client took ages to give feedback. also, need you to send over the spreadsheet ASAP thanks!"
    ),
    "💡 Wordy Ramble": (
        "At this present point in time, it is of utmost importance and criticality that we take into consideration "
        "the fact that our primary organizational objective is to achieve a significant optimization of our core operational "
        "processes in order to facilitate a higher degree of customer satisfaction moving forward into the future."
    ),
    "📝 Raw Meeting Notes": (
        "discussed Q3 goals - revenue target up 15% - team needs 2 new dev hires - marketing launching new campaign on Tuesday - "
        "action item: Sarah to draft budget proposal by Friday - next meeting Monday 10am"
    ),
}

# Sidebar Configuration
with st.sidebar:
    st.image("https://img.icons8.com/isometric-folders/100/edit-text.png", width=64)
    st.markdown("### ⚙️ Engine Settings")

    # API Key Handling
    env_api_key = os.getenv("GROQ_API_KEY", "")
    has_env_key = len(env_api_key) > 5 and not env_api_key.startswith("gsk_your_")

    if has_env_key:
        st.success("🔑 Groq API Key loaded from `.env`")
        user_api_key = env_api_key
    else:
        st.warning("⚠️ No valid key in `.env`")
        user_api_key = st.text_input(
            "Enter Groq API Key:",
            type="password",
            help="Get your free key from console.groq.com",
            placeholder="gsk_...",
        )
        if not user_api_key:
            st.info("👉 Get a free API key at [console.groq.com](https://console.groq.com/keys)")

    st.markdown("---")
    st.markdown("### 🤖 Model Config")
    selected_model = st.selectbox(
        "Choose Model:",
        options=RewordifyAI.SUPPORTED_MODELS,
        index=0,
        help="Using openai/gpt-oss-20b model.",
    )

    temperature = st.slider(
        "Creativity (Temperature):",
        min_value=0.0,
        max_value=1.0,
        value=0.4,
        step=0.1,
        help="Lower values are more precise/deterministic; higher values are more creative.",
    )

    max_tokens = st.select_slider(
        "Max Output Tokens:",
        options=[256, 512, 1024, 2048, 4096],
        value=1024,
    )

    custom_instructions = st.text_input(
        "Custom Instructions (Optional):",
        placeholder="e.g. Keep under 50 words, use bullet points",
        help="Add extra constraints to fine-tune the output.",
    )

    st.markdown("---")
    st.caption("Powered by **openai/gpt-oss-20b** • Built with Streamlit")

# Main Page Header
st.markdown('<div class="main-title">✨ Rewordify AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Transform your text instantly: Summarize, Professionalize, Simplify, Fix Grammar, or Format into Bullets.</div>',
    unsafe_allow_html=True,
)

# Preset Selector
selected_example = st.selectbox("⚡ Quick Presets / Examples:", list(EXAMPLES.keys()))
default_input_text = EXAMPLES[selected_example] if selected_example in EXAMPLES else ""

# Input Form Area
input_text = st.text_area(
    "Enter or paste your text below:",
    value=default_input_text,
    height=180,
    placeholder="Type or paste the text you want to transform...",
)

# Word / Char Counter Badges
input_word_count = len(input_text.split()) if input_text else 0
input_char_count = len(input_text) if input_text else 0

col_counters, col_actions = st.columns([1, 2])
with col_counters:
    st.caption(f"📊 **Original Stats**: {input_word_count} words | {input_char_count} chars")

# Action Selector
st.markdown("### 🎯 Select Action")
actions = [
    "📝 Summarize",
    "💼 Make professional",
    "🎈 Make simpler",
    "✍️ Fix grammar",
    "📌 Convert to bullet points",
]

selected_action_raw = st.radio(
    "Choose how you want to reword your text:",
    options=actions,
    horizontal=True,
    label_visibility="collapsed",
)

# Strip icon prefix for internal processing
action_name = selected_action_raw.split(" ", 1)[1]

# Primary Process Button
reword_button = st.button("🚀 Reword Text", use_container_width=True)

# Processing Logic
if reword_button:
    if not input_text or not input_text.strip():
        st.error("⚠️ Please enter some text before clicking Reword!")
    else:
        # Initialize AI Engine
        api_key_to_use = user_api_key or env_api_key
        ai_engine = RewordifyAI(api_key=api_key_to_use)

        if not ai_engine.is_configured():
            st.error(
                "❌ **Missing API Key**: Please provide a valid Groq API Key in your `.env` file or in the sidebar."
            )
        else:
            with st.spinner(f"⏳ Processing with Groq ({selected_model})..."):
                response = ai_engine.reword_text(
                    text=input_text,
                    action=action_name,
                    model=selected_model,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    custom_instructions=custom_instructions,
                )

            if response["success"]:
                reworded_result = response["result"]
                latency = response["latency_sec"]
                prompt_tokens = response.get("prompt_tokens", 0)
                completion_tokens = response.get("completion_tokens", 0)

                # Output Stats Calculation
                output_word_count = len(reworded_result.split())
                output_char_count = len(reworded_result)

                if input_word_count > 0:
                    word_diff_pct = round(((output_word_count - input_word_count) / input_word_count) * 100, 1)
                    diff_str = f"{word_diff_pct:+}%"
                else:
                    diff_str = "0%"

                # Display Results Layout
                st.markdown("---")
                st.markdown(f"### 🎉 Reworded Result: `{action_name}`")

                # Metrics Row
                mcol1, mcol2, mcol3, mcol4 = st.columns(4)
                with mcol1:
                    st.metric("Original Words", input_word_count)
                with mcol2:
                    st.metric("Reworded Words", output_word_count, delta=diff_str)
                with mcol3:
                    st.metric("Groq Latency", f"{latency}s")
                with mcol4:
                    st.metric("Tokens Generated", completion_tokens)

                # Side-by-Side Comparison Tabs
                tab_side, tab_reworded, tab_original = st.tabs(["↔️ Side-by-Side View", "✨ Reworded Only", "📄 Original Text"])

                with tab_side:
                    col_orig, col_new = st.columns(2)
                    with col_orig:
                        st.markdown("**Original Text:**")
                        st.info(input_text)
                    with col_new:
                        st.markdown("**Transformed Text:**")
                        st.success(reworded_result)

                with tab_reworded:
                    st.success(reworded_result)

                with tab_original:
                    st.text_area("Original Input:", value=input_text, height=150, disabled=True)

                # Action Controls: Download & Copy
                c1, c2 = st.columns([1, 4])
                with c1:
                    st.download_button(
                        label="📥 Download (.txt)",
                        data=reworded_result,
                        file_name=f"reworded_{action_name.lower().replace(' ', '_')}.txt",
                        mime="text/plain",
                    )
                with c2:
                    st.code(reworded_result, language="text")

            else:
                st.error(f"❌ Error: {response['error']}")
