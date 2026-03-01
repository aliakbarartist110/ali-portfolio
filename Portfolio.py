import streamlit as st

st.set_page_config(page_title="Ali Akbar | Creative Portfolio", layout="wide")

# --- ULTRA-MODERN GLASSMORPHISM & SMOOTH TRANSITIONS ---
st.markdown("""
    <style>
    /* Gradient Background - More attractive than solid black */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: #ffffff;
        font-family: 'Poppins', sans-serif;
    }

    /* Gaussian Blur Glass Effect (Transparent Tabs) */
    .glass-card {
        background: rgba(255, 255, 255, 0.07);
        backdrop-filter: blur(25px) saturate(180%);
        -webkit-backdrop-filter: blur(25px) saturate(180%);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 24px;
        padding: 40px;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
        
        /* Smooth Transition like After Effects F9 */
        transition: all 0.6s cubic-bezier(0.23, 1, 0.32, 1); 
    }
    
    .glass-card:hover {
        transform: translateY(-15px) scale(1.02);
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(0, 210, 255, 0.5);
        box-shadow: 0 30px 60px rgba(0, 210, 255, 0.2);
    }

    /* Neon Titles */
    .hero-name {
        font-size: 80px;
        font-weight: 800;
        background: linear-gradient(to right, #00f2fe, #4facfe, #00f2fe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0px;
        animation: fadeIn 2s ease-out;
    }

    /* After Effects Smooth Animation */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Modern Button */
    .stButton>button {
        background: rgba(0, 242, 254, 0.15);
        border: 1px solid #00f2fe;
        color: #00f2fe;
        padding: 12px 45px;
        border-radius: 15px;
        font-weight: bold;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .stButton>button:hover {
        background: #00f2fe;
        color: #000;
        box-shadow: 0 0 30px #00f2fe;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HERO SECTION ---
st.markdown('<h1 class="hero-name">ALI AKBAR</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 22px; color: #00f2fe; letter-spacing: 5px; opacity: 0.8;">DATA SCIENTIST | GRAPHIC DESIGNER | VIDEO EDITOR</p>', unsafe_allow_html=True)

st.write("##")

# --- THE THREE CORE PILLARS (3-Column Layout) ---
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
        <div class="glass-card">
            <h2 style='color: #00f2fe;'>Graphic Design</h2>
            <p style='font-size: 16px; opacity: 0.9;'>
                Turning concepts into visual masterpieces. Specialized in minimal, high-impact designs that speak louder than words.
            </p>
            <hr style='opacity: 0.2;'>
            <small>Branding | UI/UX | Sketching</small>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="glass-card">
            <h2 style='color: #00f2fe;'>Data Science</h2>
            <p style='font-size: 16px; opacity: 0.9;'>
                Extracting meaningful patterns from raw data. Combining logic with aesthetic visualization to tell a data-story.
            </p>
            <hr style='opacity: 0.2;'>
            <small>Python | Analytics | Forecasting</small>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="glass-card">
            <h2 style='color: #00f2fe;'>Video Editing</h2>
            <p style='font-size: 16px; opacity: 0.9;'>
                Crafting cinematic experiences. From smooth F9 transitions to color grading that sets the mood of your brand.
            </p>
            <hr style='opacity: 0.2;'>
            <small>After Effects | Premiere Pro | VFX</small>
        </div>
    """, unsafe_allow_html=True)

st.write("##")

# --- CALL TO ACTION ---
st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
if st.button("HIRE ME ON FIVERR"):
    st.balloons()
st.markdown("</div>", unsafe_allow_html=True)

st.write("---")
st.markdown("<p style='text-align: center; opacity: 0.5;'>Innovating at the intersection of Art & Science</p>", unsafe_allow_html=True)