import streamlit as st
import datetime

# Page configuration
st.set_page_config(
    page_title="Hello World App",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced styling
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .hero-text {
        font-size: 4rem;
        font-weight: bold;
        background: linear-gradient(120deg, #f6d365 0%, #fda085 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 20px;
        animation: fadeIn 1.5s;
    }
    .subtitle {
        font-size: 1.5rem;
        color: #ffffff;
        text-align: center;
        margin-bottom: 30px;
    }
    .card {
        background: rgba(255, 255, 255, 0.95);
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin: 20px 0;
    }
    .feature-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin: 10px 0;
        transition: transform 0.3s;
    }
    .feature-box:hover {
        transform: translateY(-5px);
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://streamlit.io/images/brand/streamlit-mark-color.png", width=100)
    st.title("Navigation")
    page = st.radio("Choose a section:", ["Home", "Features", "About"])
    st.markdown("---")
    st.markdown("### Settings")
    theme = st.selectbox("Theme", ["Default", "Dark", "Light"])
    st.markdown("---")
    st.markdown("Built with ❤️ using Streamlit")

# Main content
if page == "Home":
    # Hero section
    st.markdown('<h1 class="hero-text">🌍 Hello, World!</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Welcome to this beautiful Streamlit application</p>', unsafe_allow_html=True)

    # Metrics row
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(label="🚀 Version", value="1.0.0", delta="Latest")

    with col2:
        st.metric(label="⭐ Stars", value="999", delta="100")

    with col3:
        st.metric(label="👥 Users", value="1.2K", delta="200")

    with col4:
        current_time = datetime.datetime.now().strftime("%H:%M")
        st.metric(label="🕐 Time", value=current_time)

    st.markdown("<br>", unsafe_allow_html=True)

    # Main card
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## 👋 Welcome!")
    st.markdown("""
    This is a **beautifully designed** Hello World application built with Streamlit.
    It showcases modern UI/UX principles with:
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - 🎨 Gradient backgrounds
        - 💎 Glass-morphism effects
        - 📊 Interactive metrics
        """)

    with col2:
        st.markdown("""
        - 🎯 Responsive layouts
        - ✨ Smooth animations
        - 🌈 Beautiful color schemes
        """)

    st.markdown("</div>", unsafe_allow_html=True)

    # Interactive section
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎮 Try It Out!")

    name = st.text_input("What's your name?", placeholder="Enter your name...")

    if name:
        st.success(f"🎉 Hello, {name}! Welcome to our amazing app!")
        st.balloons()

    slider_val = st.slider("Pick your favorite number:", 0, 100, 50)
    st.info(f"You selected: **{slider_val}**")

    st.markdown("</div>", unsafe_allow_html=True)

elif page == "Features":
    st.markdown('<h1 class="hero-text">✨ Features</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">What makes this app special</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.markdown("### 🎨")
        st.markdown("**Modern Design**")
        st.markdown("Beautiful gradients and smooth animations")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.markdown("### ⚡")
        st.markdown("**Fast & Responsive**")
        st.markdown("Lightning-fast performance")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.markdown("### 🔧")
        st.markdown("**Customizable**")
        st.markdown("Easy to modify and extend")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Feature details
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 📋 Feature List")

    features = {
        "Custom CSS Styling": "Beautiful gradients and modern design patterns",
        "Interactive Components": "Engaging user interface elements",
        "Responsive Layout": "Looks great on all screen sizes",
        "Sidebar Navigation": "Easy navigation between pages",
        "Real-time Updates": "Dynamic content that updates instantly",
        "Glass-morphism Effects": "Modern UI design trends"
    }

    for feature, description in features.items():
        st.markdown(f"**{feature}**: {description}")

    st.markdown("</div>", unsafe_allow_html=True)

else:  # About page
    st.markdown('<h1 class="hero-text">ℹ️ About</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Learn more about this project</p>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## 🎯 Project Overview")
    st.markdown("""
    This is a demonstration of what's possible with Streamlit - a powerful Python framework
    for building data applications. This Hello World app showcases:

    - **Modern UI/UX Design**: Using custom CSS and HTML
    - **Interactive Elements**: Buttons, sliders, and input fields
    - **Multi-page Navigation**: Organized content structure
    - **Responsive Layout**: Adapts to different screen sizes
    """)

    st.markdown("## 🛠️ Built With")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - **Streamlit**: Framework
        - **Python**: Programming language
        - **HTML/CSS**: Custom styling
        """)

    with col2:
        st.markdown("""
        - **Gradient Backgrounds**: Visual appeal
        - **Glass-morphism**: Modern design
        - **Responsive Design**: Mobile-friendly
        """)

    st.markdown("## 📖 Getting Started")
    st.code("""
# Install Streamlit
pip install streamlit

# Run the app
streamlit run app.py
    """, language="bash")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 💡 Tip")
    st.info("You can customize this app by editing the app.py file and adding your own features!")
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: white;'>Made with Streamlit 🎈 | © 2024</div>",
    unsafe_allow_html=True
)
