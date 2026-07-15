import streamlit as st

# Custom CSS to inject for UI styling
st.markdown(
    """
    <style>
    /* Change the main app background color */
    .stApp {
        background-color: #f0f4f8;
    }
    
    /* Style all main headers and subheaders */
    h1, h2, h3 {
        color: #2e5bff !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Style the sidebar background and text */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e0e0e0;
    }
    [data-testid="stSidebar"] h2 {
        color: #ff4b4b !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title and introduction
st.title("Let's know about Shikha")
st.divider()
st.write("I'm Shikha Yadav from Pratapgarh, Currently I'm in Lucknow for completing my graduation (B.Tech) from BBD University")

# Sidebar Content
with st.sidebar:
    st.header("Education")
    st.write("• I've completed my secondary and higher secondary from Pratapgarh (UP Board)")
    st.write("• I've completed my 3 year B.Tech journey and currently in final year")
    st.divider()
    st.header("Skills")
    st.write("• HTML & CSS")
    st.write("• Python & DSA")
    st.write("• NumPy, Pandas, Seaborn, Streamlit")

# Form inputs grouped together
options = st.multiselect(
    "Choose what to know:",
    ["Skills", "Co-curricular activities", "Certificates", "Internship", "Family", "Friends", "Personal Life"]
)

known_status = st.selectbox(
    "Do you know Shikha?",
    ["Select an option", "Known", "Unknown", "Friend"]
)

# Unified Action Button
click = st.button("Enter")

if click:
    if known_status == "Select an option":
        # Slide-in warning toast animation
        st.toast("⚠️ Selection Missing!", icon="🚨")
        st.warning("⚠️ Please tell us if you know her or select a topic first!")
        
    elif known_status == "Known":
        # Sweet celebration animation for known visitors
        st.balloons()
        st.success("Awesome! Always good to see a familiar face. 🌸✨ Here is some quick info: Shikha is a dedicated B.Tech final year student at BBD University, passionate about development and data analysis. Building cool things with data and code. 💻✨ 🚀 This is enough for you. 😊💖")
        if options:
            st.info(f"✨ Since you already know her, go ask her about ** {', '.join(options) } ** directly! 😉")
            
    elif known_status == "Friend":
        # Cold freeze animation to match the friend roast!
        st.snow()
        st.markdown(
            '<div style="background-color:#ffebe6; padding:15px; border-radius:10px; border-left: 5px solid #ff4b4b;">'
            '<span style="color:#d32f2f; font-weight:bold; font-size:18px;">🔎 Access Pending... Fake Friend Alert!</span><br>'
            '<p style="color:#31333f; margin-top:5px;">'
            "If you're really her friend, why are you stalking her portfolio app to get details? "
            "You should already know everything! Don't make her call you out for snooping. Go text her instead! 🐍🤫"
            '</p>'
            '</div>',
            unsafe_allow_html=True
        )
        
    elif known_status == "Unknown":
        # Cold freeze-out animation for the stranger
        st.snow() 
        st.markdown(
            '<div style="background-color:#ff4b4b22; padding:15px; border-radius:10px; border-left: 5px solid #ff4b4b;">'
            '<span style="color:#ff4b4b; font-weight:bold; font-size:18px;">🚨 Stranger Danger!</span><br>'
            '<p style="color:#31333f; margin-top:5px; font-weight:5px;">'
            "Shikha doesn't talk to random data packets. Access denied. Error 404: The attention you're looking for doesn't exist here. Mind your own business! 🤫"
            '</p>'
            '</div>', 
            unsafe_allow_html=True
        )
        if options:
            st.write("") 
            st.markdown(
                f'<div style="background-color:#ffeb3b22; padding:15px; border-radius:10px; border-left: 5px solid #ffc107;">'
                f'<span style="color:#d32f2f; font-weight:bold; font-size:16px;">🔥 Danger Alert! 🔥</span><br>'
                f'<p style="color:#31333f; margin-top:5px;">You selected: <b> {", ".join(options) } </b>.<br><br>'
                f'Error 403: Forbidden. You lack the administrator privileges to access her life data. '
                f'Did someone invite you into her personal space, or do you just enjoy getting rejected by algorithms? 💅🚫💻</p>'
                f'</div>', 
                unsafe_allow_html=True
            )