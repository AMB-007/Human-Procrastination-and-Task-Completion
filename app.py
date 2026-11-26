import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import joblib
import os
import plotly.graph_objects as go
import plotly.express as px

# ==============================================================================
# PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="Task Completion AI • Behavioral Intelligence Suite",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================================================================
# PROFESSIONAL OBSIDIAN & ELECTRIC INDIGO THEME + FLOATING NAVBAR
# ==============================================================================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Comfortable main container spacing */
    .main .block-container {
        padding-top: 1.2rem !important;
        padding-bottom: 3rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 1400px !important;
        margin: 0 auto !important;
    }

    /* Disable manual typing and blinking cursor in all selectbox dropdowns */
    div[data-baseweb="select"] input {
        caret-color: transparent !important;
        user-select: none !important;
        -webkit-user-select: none !important;
        cursor: pointer !important;
    }
    div[data-baseweb="select"] {
        cursor: pointer !important;
        border-radius: 8px !important;
    }

    /* Widget Labels */
    label[data-testid="stWidgetLabel"] {
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        color: #94A3B8 !important;
        letter-spacing: 0.02em;
    }

    /* Slider track and thumb overrides */
    div[data-baseweb="slider"] div[role="slider"] {
        background-color: #6366F1 !important;
        border: 2px solid #FFFFFF !important;
        box-shadow: 0 0 10px rgba(99, 102, 241, 0.6) !important;
        width: 16px !important;
        height: 16px !important;
    }

    /* Floating Top Brand Header */
    .top-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 1.4rem;
        background: linear-gradient(180deg, rgba(30, 41, 59, 0.5) 0%, rgba(15, 23, 42, 0.7) 100%);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        margin-bottom: 1.2rem;
        backdrop-filter: blur(12px);
        box-shadow: 0 4px 25px rgba(0, 0, 0, 0.25);
    }
    .brand-title {
        font-size: 1.45rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(135deg, #FFFFFF 0%, #C7D2FE 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .brand-subtitle {
        font-size: 0.78rem;
        color: #94A3B8;
        margin-top: 0.15rem;
    }
    .header-badges {
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .status-badge {
        font-size: 0.74rem;
        font-weight: 600;
        padding: 0.35rem 0.8rem;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }

    /* Floating Navbar Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: rgba(19, 27, 46, 0.85);
        padding: 0.45rem 0.6rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(12px);
        margin-bottom: 1.6rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 42px;
        padding: 0 1.4rem;
        border-radius: 8px;
        color: #94A3B8;
        font-weight: 600;
        font-size: 0.88rem;
        border: none;
        background: transparent;
        transition: all 0.2s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #F8FAFC;
        background: rgba(99, 102, 241, 0.12);
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #4F46E5 0%, #6366F1 100%) !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 14px rgba(79, 70, 229, 0.35) !important;
    }
    .stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {
        display: none !important;
    }

    /* Cards & Containers */
    .content-card {
        background: rgba(19, 27, 46, 0.75);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1.4rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
    }
    .card-title {
        font-size: 0.85rem;
        font-weight: 700;
        color: #818CF8;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        margin-bottom: 0.8rem;
        padding-bottom: 0.4rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        display: flex;
        align-items: center;
        gap: 0.45rem;
    }

    /* KPI metric tiles */
    .kpi-tile {
        background: linear-gradient(180deg, rgba(22, 32, 53, 0.85) 0%, rgba(15, 23, 42, 0.95) 100%);
        border: 1px solid rgba(99, 102, 241, 0.22);
        border-radius: 10px;
        padding: 1rem 0.8rem;
        text-align: center;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .kpi-tile:hover {
        border-color: rgba(99, 102, 241, 0.6);
        transform: translateY(-2px);
    }
    .kpi-num {
        font-size: 1.5rem;
        font-weight: 800;
        color: #60A5FA;
        letter-spacing: -0.01em;
    }
    .kpi-desc {
        font-size: 0.72rem;
        font-weight: 600;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-top: 0.2rem;
    }

    /* Output Results Box */
    .res-card-success {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.14) 0%, rgba(6, 78, 59, 0.4) 100%);
        border: 1px solid #10B981;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 0 30px rgba(16, 185, 129, 0.2);
    }
    .res-card-danger {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.14) 0%, rgba(127, 29, 29, 0.4) 100%);
        border: 1px solid #EF4444;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 0 30px rgba(239, 68, 68, 0.2);
    }
    .res-status {
        font-size: 1.35rem;
        font-weight: 800;
        letter-spacing: 0.02em;
        margin-bottom: 0.35rem;
    }
    .res-meta {
        font-size: 0.92rem;
        color: #CBD5E1;
    }

    /* Primary CTA Button */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #4F46E5 0%, #6366F1 100%);
        color: #FFFFFF;
        font-size: 1.02rem;
        font-weight: 700;
        padding: 0.75rem 1.8rem;
        border-radius: 8px;
        border: 1px solid rgba(165, 180, 252, 0.3);
        box-shadow: 0 4px 18px rgba(79, 70, 229, 0.4);
        width: 100%;
        transition: all 0.2s ease;
    }
    div.stButton > button:first-child:hover {
        background: linear-gradient(135deg, #4338CA 0%, #4F46E5 100%);
        box-shadow: 0 6px 24px rgba(79, 70, 229, 0.6);
        transform: translateY(-1px);
    }
    </style>
""", unsafe_allow_html=True)

# Lock dropdowns to click-only (zero typing)
components.html(
    """
    <script>
    function lockDropdowns() {
        const doc = window.parent.document;
        const inputs = doc.querySelectorAll('div[data-baseweb="select"] input');
        inputs.forEach(input => {
            if (!input.dataset.locked) {
                input.dataset.locked = "true";
                input.setAttribute('readonly', 'true');
                input.setAttribute('inputmode', 'none');
                input.style.caretColor = 'transparent';
                input.style.cursor = 'pointer';
                input.addEventListener('beforeinput', (e) => e.preventDefault());
                input.addEventListener('keydown', (e) => {
                    if (!['ArrowDown', 'ArrowUp', 'Enter', 'Escape', 'Tab'].includes(e.key)) {
                        e.preventDefault();
                    }
                });
            }
        });
    }
    setInterval(lockDropdowns, 250);
    lockDropdowns();
    </script>
    """,
    height=0,
    width=0
)

# ==============================================================================
# PLOTLY DARK THEME HELPER
# ==============================================================================
def apply_dark_layout(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#CBD5E1", family="Inter, sans-serif", size=11),
        margin=dict(t=35, b=30, l=15, r=15),
        height=height,
        xaxis=dict(gridcolor="rgba(255, 255, 255, 0.06)", zerolinecolor="rgba(255, 255, 255, 0.1)"),
        yaxis=dict(gridcolor="rgba(255, 255, 255, 0.06)", zerolinecolor="rgba(255, 255, 255, 0.1)")
    )
    return fig

# ==============================================================================
# LOAD SYSTEM ARTIFACTS
# ==============================================================================
@st.cache_resource
def load_data():
    base = os.path.dirname(os.path.abspath(__file__))
    models = joblib.load(os.path.join(base, "all_models.joblib"))
    scaler = joblib.load(os.path.join(base, "scaler.joblib"))
    features = joblib.load(os.path.join(base, "features.joblib"))
    sample = pd.read_csv(os.path.join(base, "sample_dataset.csv"))
    eda = joblib.load(os.path.join(base, "eda_data.joblib"))
    return models, scaler, features, sample, eda

try:
    models_dict, scaler, feature_columns, sample_df, eda_data = load_data()
except Exception as e:
    st.error(f"Error loading system artifacts: {e}")
    st.stop()

# ==============================================================================
# TOP BRAND HEADER BAR
# ==============================================================================
st.markdown("""
<div class="top-header">
    <div>
        <div class="brand-title">⚡ Task Completion AI</div>
        <div class="brand-subtitle">Human Procrastination & Behavioral Intelligence Engine • Multi-Model Benchmark</div>
    </div>
    <div class="header-badges">
        <div class="status-badge" style="background: rgba(16, 185, 129, 0.15); color: #34D399; border-color: rgba(16, 185, 129, 0.3);">
            ● System Active
        </div>
        <div class="status-badge" style="background: rgba(99, 102, 241, 0.15); color: #A5B4FC; border-color: rgba(99, 102, 241, 0.3);">
            📊 615,671 Records
        </div>
        <div class="status-badge" style="background: rgba(56, 189, 248, 0.15); color: #38BDF8; border-color: rgba(56, 189, 248, 0.3);">
            ⚡ 4 Models Online
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# PROPER FLOATING NAVBAR
# ==============================================================================
tab_pred, tab_bench, tab_eda, tab_pipe = st.tabs([
    "🎯 Real-Time Predictor", 
    "📊 Model Benchmark", 
    "📁 Dataset & EDA (Notebook)", 
    "🔬 Data Pipeline & Architecture"
])

# ==============================================================================
# VIEW 1: REAL-TIME PREDICTOR
# ==============================================================================
with tab_pred:
    # Model Selection & Quick Presets Strip
    ctrl_col1, ctrl_col2 = st.columns([1.5, 2.5])
    with ctrl_col1:
        selected_model_name = st.selectbox(
            "Select Classification Model:",
            list(models_dict.keys()),
            index=0
        )
        meta = models_dict[selected_model_name]
        active_model = meta["model"]

    with ctrl_col2:
        preset = st.radio(
            "Quick Scenario Presets:",
            ["Standard Student", "High Focus Flow", "Severe Burnout Crisis"],
            horizontal=True
        )

    if preset == "High Focus Flow":
        p_sleep, p_fatigue, p_energy, p_debt = 8.0, 2.0, 8.5, 0.2
        p_focus, p_motivation, p_stress, p_burnout = 9.0, 8.5, 2.0, 0.5
        p_profile, p_life, p_task, p_priority = "Disciplined", "Normal Routine", "Work", "High"
        p_diff, p_est, p_actual, p_procrast, p_distract_type, p_distract_mins = 4.0, 60, 65, 5, "Water Break", 10
        p_mood, p_satisfaction = "Neutral", 8.5
    elif preset == "Severe Burnout Crisis":
        p_sleep, p_fatigue, p_energy, p_debt = 4.0, 8.5, 2.0, 3.5
        p_focus, p_motivation, p_stress, p_burnout = 2.0, 2.5, 8.5, 4.0
        p_profile, p_life, p_task, p_priority = "Chronic Procrastinator", "Exam/Project Crunch", "Study", "Critical"
        p_diff, p_est, p_actual, p_procrast, p_distract_type, p_distract_mins = 8.0, 120, 210, 90, "TikTok", 80
        p_mood, p_satisfaction = "Stressed", 2.0
    else:
        p_sleep, p_fatigue, p_energy, p_debt = 7.0, 4.0, 6.5, 0.8
        p_focus, p_motivation, p_stress, p_burnout = 7.0, 6.5, 4.0, 1.2
        p_profile, p_life, p_task, p_priority = "Student", "Normal Routine", "Study", "Medium"
        p_diff, p_est, p_actual, p_procrast, p_distract_type, p_distract_mins = 5.0, 60, 75, 25, "YouTube", 20
        p_mood, p_satisfaction = "Neutral", 6.5

    st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)

    # 3-Column Input Grid
    in_col1, in_col2, in_col3 = st.columns(3)

    with in_col1:
        st.markdown("""
        <div class="content-card">
            <div class="card-title">⚡ Physical & Sleep Telemetry</div>
        """, unsafe_allow_html=True)
        sleep_hours = st.slider("Sleep Hours", 0.0, 12.0, float(p_sleep), 0.5)
        fatigue_level = st.slider("Fatigue Level (1-10)", 1.0, 10.0, float(p_fatigue), 0.5)
        energy_level = st.slider("Energy Level (1-10)", 1.0, 10.0, float(p_energy), 0.5)
        state_sleep_debt = st.slider("State Sleep Debt Index (0-5)", 0.0, 5.0, float(p_debt), 0.1)
        st.markdown("</div>", unsafe_allow_html=True)

    with in_col2:
        st.markdown("""
        <div class="content-card">
            <div class="card-title">🧠 Cognitive State & Emotion</div>
        """, unsafe_allow_html=True)
        focus_level = st.slider("Focus Level (1-10)", 1.0, 10.0, float(p_focus), 0.5)
        motivation = st.slider("Motivation Level (1-10)", 1.0, 10.0, float(p_motivation), 0.5)
        stress_level = st.slider("Stress Level (1-10)", 1.0, 10.0, float(p_stress), 0.5)
        state_burnout = st.slider("Burnout Index (0-5)", 0.0, 5.0, float(p_burnout), 0.1)
        mood_label = st.selectbox(
            "Emotional Mood State", 
            ["Neutral", "Stressed", "Anxious", "Tired", "Excited", "Happy"],
            index=["Neutral", "Stressed", "Anxious", "Tired", "Excited", "Happy"].index(p_mood)
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with in_col3:
        st.markdown("""
        <div class="content-card">
            <div class="card-title">📋 Task Context & Delays</div>
        """, unsafe_allow_html=True)
        profile = st.selectbox(
            "User Profile Archetype", 
            ["Student", "Disciplined", "Perfectionist", "Chronic Procrastinator", "Busy Worker"],
            index=["Student", "Disciplined", "Perfectionist", "Chronic Procrastinator", "Busy Worker"].index(p_profile)
        )
        task_priority = st.selectbox(
            "Task Priority Level", 
            ["Low", "Medium", "High", "Critical"],
            index=["Low", "Medium", "High", "Critical"].index(p_priority)
        )
        task_type = st.selectbox(
            "Task Category", 
            ["Study", "Work", "Reading", "Personal Project", "Exercise", "Meeting", "Household", "Shopping", "Cooking", "Hobby", "Travel"],
            index=["Study", "Work", "Reading", "Personal Project", "Exercise", "Meeting", "Household", "Shopping", "Cooking", "Hobby", "Travel"].index(p_task)
        )
        distraction_type = st.selectbox(
            "Primary Distraction Source", 
            ["YouTube", "Instagram", "TikTok", "Netflix", "Gaming", "Quick Messaging", "WhatsApp", "Chatting", "Snacking", "Water Break", "Oversleeping", "Household Chores", "Doorbell", "Phone Call"],
            index=["YouTube", "Instagram", "TikTok", "Netflix", "Gaming", "Quick Messaging", "WhatsApp", "Chatting", "Snacking", "Water Break", "Oversleeping", "Household Chores", "Doorbell", "Phone Call"].index(p_distract_type)
        )
        procrast_duration = st.slider("Procrastination Delay (Minutes)", 0, 240, int(p_procrast), 5)
        distract_duration = st.slider("Distraction Duration (Minutes)", 0, 240, int(p_distract_mins), 5)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

    # Big Prominent Action Button
    run_pred = st.button("⚡ Run Task Completion Prediction", use_container_width=True)

    # Strictly compute and cache prediction only when button is clicked!
    if run_pred:
        input_df = pd.DataFrame(0.0, index=[0], columns=feature_columns)
        priority_map = {'Low': 0, 'Medium': 1, 'High': 2, 'Critical': 3}
        
        input_df.at[0, 'Sleep_Hours'] = float(sleep_hours)
        input_df.at[0, 'Fatigue_Level'] = float(fatigue_level)
        input_df.at[0, 'Energy_Level'] = float(energy_level)
        input_df.at[0, 'Task_Difficulty'] = float(p_diff)
        input_df.at[0, 'Est_Duration_Mins'] = float(p_est)
        input_df.at[0, 'Stress_Level'] = float(stress_level)
        input_df.at[0, 'Motivation'] = float(motivation)
        input_df.at[0, 'Focus_Level'] = float(focus_level)
        input_df.at[0, 'Distraction_Duration_Mins'] = float(distract_duration)
        input_df.at[0, 'Procrastination_Mins'] = float(procrast_duration)
        input_df.at[0, 'Actual_Duration_Mins'] = float(p_actual)
        input_df.at[0, 'Satisfaction'] = float(p_satisfaction)
        input_df.at[0, 'State_Burnout'] = float(state_burnout)
        input_df.at[0, 'State_Sleep_Debt'] = float(state_sleep_debt)
        input_df.at[0, 'Task_Priority'] = float(priority_map[task_priority])
        
        for cat in [f"Profile_{profile}", f"Life_Event_Context_{p_life}", f"Task_Type_{task_type}", f"Mood_Label_{mood_label}", f"Distraction_Type_{distraction_type}"]:
            if cat in input_df.columns:
                input_df.at[0, cat] = 1.0

        scaled_vec = scaler.transform(input_df)
        pred_class = active_model.predict(scaled_vec)[0]
        
        if hasattr(active_model, "predict_proba"):
            probs = active_model.predict_proba(scaled_vec)[0]
            prob_done = probs[1] * 100
            prob_not = probs[0] * 100
        else:
            prob_done = 100.0 if pred_class == 1 else 0.0
            prob_not = 100.0 - prob_done

        st.session_state['cached_prediction'] = {
            'pred_class': int(pred_class),
            'prob_done': float(prob_done),
            'prob_not': float(prob_not),
            'model_name': selected_model_name,
            'accuracy': meta['accuracy'],
            'f1': meta['f1'],
            'focus': float(focus_level),
            'burnout': float(state_burnout)
        }

    st.markdown("<div style='height: 1.2rem;'></div>", unsafe_allow_html=True)

    # Prediction Output Section
    st.markdown("### 📊 Inference Evaluation")
    if 'cached_prediction' in st.session_state:
        res = st.session_state['cached_prediction']
        
        out_c1, out_c2 = st.columns([1.2, 1])

        with out_c1:
            if res['pred_class'] == 1:
                st.markdown(f"""
                <div class="res-card-success">
                    <div class="res-status" style="color: #34D399;">✅ PREDICTION: TASK WILL BE COMPLETED</div>
                    <div class="res-meta">
                        Probability of Completion: <strong>{res['prob_done']:.1f}%</strong> • Model: <strong>{res['model_name']}</strong>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="res-card-danger">
                    <div class="res-status" style="color: #F87171;">⚠️ PREDICTION: HIGH PROCRASTINATION / ABANDONMENT RISK</div>
                    <div class="res-meta">
                        Probability of Incompletion: <strong>{res['prob_not']:.1f}%</strong> • Model: <strong>{res['model_name']}</strong>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<div style='height: 0.6rem;'></div>", unsafe_allow_html=True)
            
            # Key Cognitive Drivers
            k_d1, k_d2, k_d3 = st.columns(3)
            with k_d1:
                st.markdown(f"""
                <div class="kpi-tile">
                    <div class="kpi-num">{res['accuracy']}</div>
                    <div class="kpi-desc">Model Test Accuracy</div>
                </div>
                """, unsafe_allow_html=True)
            with k_d2:
                st.markdown(f"""
                <div class="kpi-tile">
                    <div class="kpi-num">{res['f1']}</div>
                    <div class="kpi-desc">Weighted F1-Score</div>
                </div>
                """, unsafe_allow_html=True)
            with k_d3:
                st.markdown(f"""
                <div class="kpi-tile">
                    <div class="kpi-num">{res['focus']:.1f} / 10</div>
                    <div class="kpi-desc">Focus Intensity</div>
                </div>
                """, unsafe_allow_html=True)

        with out_c2:
            fig_bar = go.Figure(go.Bar(
                x=[res['prob_done'], res['prob_not']],
                y=["Completed (1)", "Incomplete (0)"],
                orientation='h',
                marker=dict(color=["#10B981", "#EF4444"]),
                text=[f"{res['prob_done']:.1f}%", f"{res['prob_not']:.1f}%"],
                textposition='auto',
                textfont=dict(color='#FFFFFF', size=12)
            ))
            fig_bar.update_layout(
                title="Completion vs Risk Probability",
                xaxis=dict(range=[0, 100], title="Probability (%)")
            )
            apply_dark_layout(fig_bar, height=190)
            st.plotly_chart(fig_bar, use_container_width=True)

    else:
        st.markdown("""
        <div style="background: rgba(19, 27, 46, 0.6); border: 1px dashed rgba(99, 102, 241, 0.35); border-radius: 12px; padding: 3.5rem 2rem; text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 0.6rem;">⚡</div>
            <div style="font-size: 1.15rem; font-weight: 700; color: #F8FAFC; margin-bottom: 0.35rem;">Awaiting Model Inference</div>
            <div style="font-size: 0.88rem; color: #94A3B8; max-width: 360px; margin: 0 auto; line-height: 1.5;">
                Configure the behavioral and cognitive parameters above, then tap <span style="color: #818CF8; font-weight: 600;">Run Task Completion Prediction</span> to evaluate task execution probability.
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==============================================================================
# VIEW 2: MODEL BENCHMARK
# ==============================================================================
with tab_bench:
    st.markdown("### 📊 Multi-Model Performance Benchmark")
    st.markdown("Comprehensive evaluation across 184,702 test samples directly from the notebook training pipeline.")

    # Top KPI summary for models
    b_k1, b_k2, b_k3, b_k4 = st.columns(4)
    with b_k1:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">87.29%</div><div class="kpi-desc">Top Accuracy (Decision Tree)</div></div>', unsafe_allow_html=True)
    with b_k2:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">86.65%</div><div class="kpi-desc">Random Forest Accuracy</div></div>', unsafe_allow_html=True)
    with b_k3:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">86.73%</div><div class="kpi-desc">Top F1-Score</div></div>', unsafe_allow_html=True)
    with b_k4:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">184,702</div><div class="kpi-desc">Holdout Test Samples</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

    bm_col1, bm_col2 = st.columns([1.1, 1], gap="medium")

    with bm_col1:
        st.markdown("#### Comparison Matrix (Notebook Cell 59)")
        models_df = pd.DataFrame({
            "Model Name": ["Model 1 (KNN)", "Model 2 (Decision Tree)", "Model 3 (Random Forest)", "Model 4 (Naive Bayes)"],
            "Accuracy": [0.8076, 0.8729, 0.8665, 0.8193],
            "F1-Score": [0.7991, 0.8673, 0.8570, 0.8060],
            "Algorithm Family": ["Instance-Based (k=5)", "Tree Classifier (Depth 8)", "Ensemble Bagging (50 Trees)", "Gaussian Probabilistic"]
        })
        st.dataframe(
            models_df.style.format({"Accuracy": "{:.2%}", "F1-Score": "{:.2%}"}),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)

        # Accuracy Comparison Bar Chart with exact colors from Notebook Cell 60
        fig_cmp = go.Figure(go.Bar(
            x=models_df["Model Name"],
            y=models_df["Accuracy"],
            marker=dict(
                color=['royalblue', 'green', 'orange', 'purple'],
                line=dict(color='rgba(255, 255, 255, 0.2)', width=1)
            ),
            text=[f"{v:.2%}" for v in models_df["Accuracy"]],
            textposition='outside',
            textfont=dict(color='#FFFFFF', size=12)
        ))
        fig_cmp.update_layout(
            yaxis_range=[0.70, 0.95],
            title="Model Accuracy Comparison (Notebook Cell 60)"
        )
        apply_dark_layout(fig_cmp, height=300)
        st.plotly_chart(fig_cmp, use_container_width=True)

    with bm_col2:
        st.markdown("#### Top Decision Features (Random Forest)")
        rf_m = models_dict["Random Forest Classifier"]["model"]
        top_feats = pd.Series(rf_m.feature_importances_, index=feature_columns).sort_values(ascending=False).head(10).reset_index()
        top_feats.columns = ["Feature", "Importance"]
        top_feats["Importance (%)"] = top_feats["Importance"] * 100

        fig_f = px.bar(
            top_feats.sort_values(by="Importance (%)", ascending=True),
            x="Importance (%)",
            y="Feature",
            orientation="h",
            color="Importance (%)",
            color_continuous_scale="Purples"
        )
        fig_f.update_layout(title="Feature Importance Ranking (Gini Impurity)")
        apply_dark_layout(fig_f, height=420)
        st.plotly_chart(fig_f, use_container_width=True)

# ==============================================================================
# VIEW 3: DATASET & EDA (Directly from Notebook Cells 29–42)
# ==============================================================================
with tab_eda:
    st.markdown("### 📁 Exploratory Data Analysis & Feature Distributions")
    st.markdown("Detailed visual breakdown extracted strictly from the exploratory cells in `machine_learning.ipynb`.")

    # KPI Strip
    d_k1, d_k2, d_k3, d_k4, d_k5, d_k6 = st.columns(6)
    with d_k1:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">615,671</div><div class="kpi-desc">Clean Records</div></div>', unsafe_allow_html=True)
    with d_k2:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">12,195</div><div class="kpi-desc">Duplicates Cut</div></div>', unsafe_allow_html=True)
    with d_k3:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">8</div><div class="kpi-desc">Dropped Cols</div></div>', unsafe_allow_html=True)
    with d_k4:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">21</div><div class="kpi-desc">Core Features</div></div>', unsafe_allow_html=True)
    with d_k5:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">49</div><div class="kpi-desc">Dimensions</div></div>', unsafe_allow_html=True)
    with d_k6:
        st.markdown('<div class="kpi-tile"><div class="kpi-num">26.1%</div><div class="kpi-desc">Completion Rate</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height: 1.2rem;'></div>", unsafe_allow_html=True)

    # Row 1: Profile & Life Event Context
    eda_r1_c1, eda_r1_c2 = st.columns(2)
    with eda_r1_c1:
        prof_counts = eda_data['profile']
        fig_prof = go.Figure(go.Bar(
            x=prof_counts.index,
            y=prof_counts.values,
            marker=dict(
                color=['red', 'blue', 'green', 'orange', 'purple'],
                line=dict(color='rgba(255, 255, 255, 0.2)', width=1)
            ),
            text=prof_counts.values,
            textposition='outside',
            textfont=dict(color='#FFFFFF', size=11)
        ))
        fig_prof.update_layout(title="Profile Distribution (Notebook Cell 30 • 615,671 Records)", xaxis_title="Profile", yaxis_title="Count")
        apply_dark_layout(fig_prof, height=320)
        st.plotly_chart(fig_prof, use_container_width=True)

    with eda_r1_c2:
        life_counts = eda_data['life_event']
        fig_life = go.Figure(go.Pie(
            labels=life_counts.index,
            values=life_counts.values,
            hole=0.45,
            marker_colors=['teal', 'coral', 'gold'],
            textinfo='label+percent',
            textfont=dict(color='#FFFFFF', size=12)
        ))
        fig_life.update_layout(title="Life Event Percentage (Notebook Cell 32 • 615,671 Records)")
        apply_dark_layout(fig_life, height=320)
        st.plotly_chart(fig_life, use_container_width=True)

    # Row 2: Task Priority & Mood Distribution
    eda_r2_c1, eda_r2_c2 = st.columns(2)
    with eda_r2_c1:
        pri_counts = eda_data['priority']
        fig_pri = go.Figure(go.Pie(
            labels=pri_counts.index,
            values=pri_counts.values,
            hole=0.45,
            marker_colors=['skyblue', 'lightgreen', 'orange', 'crimson'],
            textinfo='label+percent',
            textfont=dict(color='#FFFFFF', size=12)
        ))
        fig_pri.update_layout(title="Task Priority Percentage (Notebook Cell 34 • 615,671 Records)")
        apply_dark_layout(fig_pri, height=320)
        st.plotly_chart(fig_pri, use_container_width=True)

    with eda_r2_c2:
        mood_counts = eda_data['mood']
        fig_mood = go.Figure(go.Bar(
            x=mood_counts.index,
            y=mood_counts.values,
            marker=dict(
                color=['royalblue', 'darkorange', 'seagreen', 'firebrick', 'mediumpurple', 'gold'],
                line=dict(color='rgba(255, 255, 255, 0.2)', width=1)
            ),
            text=mood_counts.values,
            textposition='outside',
            textfont=dict(color='#FFFFFF', size=11)
        ))
        fig_mood.update_layout(title="Mood Distribution (Notebook Cell 36 • 615,671 Records)", xaxis_title="Mood", yaxis_title="Count")
        apply_dark_layout(fig_mood, height=320)
        st.plotly_chart(fig_mood, use_container_width=True)

    # Row 3: Task Type & Distraction Distribution
    eda_r3_c1, eda_r3_c2 = st.columns(2)
    with eda_r3_c1:
        task_counts = eda_data['task_type']
        fig_task = px.bar(
            x=task_counts.index,
            y=task_counts.values,
            color=task_counts.index,
            color_discrete_sequence=px.colors.qualitative.T10,
            text=task_counts.values
        )
        fig_task.update_traces(textposition='outside', textfont=dict(color='#FFFFFF', size=11))
        fig_task.update_layout(title="Task Type Distribution (Notebook Cell 38 • 615,671 Records)", xaxis_title="Task Type", yaxis_title="Count", showlegend=False)
        apply_dark_layout(fig_task, height=340)
        st.plotly_chart(fig_task, use_container_width=True)

    with eda_r3_c2:
        dist_counts = eda_data['distraction'].head(10)
        fig_dist = px.bar(
            x=dist_counts.index,
            y=dist_counts.values,
            color=dist_counts.index,
            color_discrete_sequence=px.colors.qualitative.Dark24,
            text=dist_counts.values
        )
        fig_dist.update_traces(textposition='outside', textfont=dict(color='#FFFFFF', size=11))
        fig_dist.update_layout(title="Distraction Type Distribution (Notebook Cell 40 • 615,671 Records)", xaxis_title="Distraction", yaxis_title="Count", showlegend=False)
        apply_dark_layout(fig_dist, height=340)
        st.plotly_chart(fig_dist, use_container_width=True)

    st.markdown("---")
    st.markdown("#### Correlation Heatmap of Numeric Features (Notebook Cell 41 & 42)")
    corr_matrix = eda_data['correlation']

    fig_heat = px.imshow(
        corr_matrix,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        aspect="auto"
    )
    fig_heat.update_layout(title="Pearson Correlation Heatmap (Notebook Cell 42 • Full 615,671 Records)")
    apply_dark_layout(fig_heat, height=650)
    st.plotly_chart(fig_heat, use_container_width=True)

    st.info(
        "💡 **Key Insights from Notebook Correlation Matrix:**\n"
        "- **Positive Drivers**: `Focus_Level` (+0.54) and `Satisfaction` (+0.47) show the strongest alignment with task completion.\n"
        "- **Negative Drivers**: `State_Burnout` (-0.41), `Fatigue_Level` (-0.36), and `State_Sleep_Debt` (-0.31) strongly induce task procrastination.\n"
        "- **Uncorrelated**: `Task_Difficulty` (-0.01) and `Est_Duration_Mins` (+0.00) show virtually zero direct influence."
    )

# ==============================================================================
# VIEW 4: DATA PIPELINE & ARCHITECTURE
# ==============================================================================
with tab_pipe:
    st.markdown("### 🔬 Data Preprocessing Pipeline & System Architecture")
    st.markdown("The 7-stage transformations executed from raw telemetry to trained machine learning models:")

    pipe_df = pd.DataFrame([
        {"Stage": "1. Ingestion", "Transformation": "pd.read_csv('Human_Procrastination.csv')", "Result": "627,866 raw rows across 29 original attributes."},
        {"Stage": "2. Deduplication", "Transformation": "df.drop_duplicates().reset_index(drop=True)", "Result": "12,195 duplicate rows eliminated (615,671 unique samples)."},
        {"Stage": "3. Feature Trimming", "Transformation": "df.drop(columns=drop_cols)", "Result": "8 non-informative columns dropped (Participant ID, Date, Location, etc.)."},
        {"Stage": "4. String Cleaning", "Transformation": "Regex unit removal ('hrs', 'mins') & comma parsing", "Result": "Clean float conversions for duration, sleep, and fatigue."},
        {"Stage": "5. Imputation", "Transformation": "df.fillna(median) for nums & df.fillna(mode) for cats", "Result": "0 null values: Skewed numbers filled with median, categories with mode."},
        {"Stage": "6. Encoding", "Transformation": "Ordinal mapping (Priority 0-3) + One-Hot Encoding", "Result": "Transformed 21 core features into 49 clean model input dimensions."},
        {"Stage": "7. Normalization & Split", "Transformation": "StandardScaler & Stratified Split (70:30)", "Result": "430,969 training samples / 184,702 test samples."}
    ])
    st.dataframe(pipe_df, use_container_width=True, hide_index=True)

    st.markdown("<div style='height: 1.2rem;'></div>", unsafe_allow_html=True)
    st.markdown("#### Cleaned Dataset Explorer (5,000 Representative Records)")
    st.dataframe(sample_df, use_container_width=True, height=350)
