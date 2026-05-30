
import streamlit as st
from pathlib import Path

# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="Aryan Kaushik | Data Scientist",
    page_icon="🚀",
    layout="wide"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

.hero{
    background: linear-gradient(135deg,#0f172a,#1e293b);
    padding:2rem;
    border-radius:20px;
    color:white;
    text-align:center;
}

.skill{
    background:#262730;
    padding:10px;
    margin:5px;
    border-radius:10px;
    text-align:center;
    font-weight:bold;
}

.project{
    border:1px solid #444;
    padding:20px;
    border-radius:15px;
    margin-bottom:20px;
}

.footer{
    text-align:center;
    padding:20px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# PERSONAL DETAILS
# ----------------------------------

NAME = "Aryan Kaushik"

EMAIL = "aryankaushik11234@gmail.com"

PHONE = "+91 8954570775"

GITHUB = "https://github.com/aryan-io-ux"

LINKEDIN = "https://www.linkedin.com/in/aryan-kaushik-228021252"

IBM_CERTIFICATE = (
    "https://courses.ibmcep.cognitiveclass.ai/"
    "certificates/a0a4cf40f7f04f2382791474948f80d3"
)

# ----------------------------------
# SIDEBAR
# ----------------------------------

with st.sidebar:

    try:
        st.image("profile.jpg", width=220)
    except:
        st.warning("Add profile.jpg")

    st.title("Aryan Kaushik")

    st.write("Data Scientist")
    st.write("Machine Learning Engineer")
    st.write("Generative AI Enthusiast")

    st.markdown("---")

    st.write("📧", EMAIL)
    st.write("📱", PHONE)

    st.markdown("---")

    st.link_button("🔗 GitHub", GITHUB)

    st.link_button("💼 LinkedIn", LINKEDIN)

    if Path("resume.pdf").exists():

        with open("resume.pdf", "rb") as file:

            st.download_button(
                "📄 Download Resume",
                file,
                file_name="Aryan_Kaushik_Resume.pdf",
                mime="application/pdf"
            )

# ----------------------------------
# HERO SECTION
# ----------------------------------

st.markdown(f"""
<div class="hero">
<h1>{NAME}</h1>

<h3>
Data Scientist |
Machine Learning Engineer |
Generative AI Enthusiast
</h3>

<p>
Building AI-powered solutions using
Machine Learning,
Data Science,
Deep Learning,
and Generative AI.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ----------------------------------
# ABOUT
# ----------------------------------

st.header("👨‍💻 About Me")

st.write("""
Final-year B.Tech Computer Science student at
VIT Bhopal University with a strong interest in
Machine Learning, Data Science, Deep Learning
and Generative AI.

I enjoy building intelligent systems,
analyzing data,
and creating AI-driven solutions
for real-world problems.
""")

# ----------------------------------
# EDUCATION
# ----------------------------------

st.header("🎓 Education")

st.markdown("""
### VIT Bhopal University

Bachelor of Technology (B.Tech)

Computer Science Engineering

2022 - 2026

**CGPA: 7.78 / 10**
""")

st.markdown("""
### JP Academy, Meerut

**Class XII:** 70%

**Class X:** 86%
""")

# ----------------------------------
# SKILLS
# ----------------------------------

st.header("🛠 Technical Skills")

skills = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Generative AI",
    "TensorFlow",
    "PyTorch",
    "Scikit-Learn",
    "Pandas",
    "NumPy",
    "MySQL",
    "MongoDB",
    "Git",
    "GitHub",
    "Streamlit",
    "Data Analysis",
    "Feature Engineering",
    "Model Evaluation"
]

cols = st.columns(4)

for i, skill in enumerate(skills):
    cols[i % 4].markdown(
        f"<div class='skill'>{skill}</div>",
        unsafe_allow_html=True
    )

# ----------------------------------
# PROJECTS
# ----------------------------------

st.header("🚀 Featured Projects")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="project">

    <h3>🌾 YieldWise</h3>

    AI-powered agriculture analytics platform.

    Features:
    <ul>
    <li>RSSD Prediction</li>
    <li>Machine Learning Models</li>
    <li>Data Visualization</li>
    <li>Streamlit Dashboard</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "View YieldWise",
        "https://github.com/aryan-io-ux/YieldWise"
    )

with col2:

    st.markdown("""
    <div class="project">

    <h3>🤖 ChatBoat</h3>

    AI-powered chatbot project.

    Features:
    <ul>
    <li>Conversational AI</li>
    <li>NLP Concepts</li>
    <li>User Query Handling</li>
    <li>Intelligent Responses</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "View ChatBoat",
        "https://github.com/aryan-io-ux/CHATBOAT"
    )

# ----------------------------------
# CERTIFICATIONS
# ----------------------------------

st.header("📜 Certifications")

col1, col2 = st.columns(2)

with col1:

    st.success("""
    🏅 IBM Gen AI Using Watsonx

    IBM Career Education Program

    2025
    """)

    st.link_button(
        "🔗 View IBM Certificate",
        IBM_CERTIFICATE
    )

with col2:

    st.success("""
    🏅 Gen AI Training Program

    Certificate of Completion

    2025
    """)

if Path("certificates.pdf").exists():

    with open("certificates.pdf", "rb") as file:

        st.download_button(
            "📥 Download Certificates",
            file,
            file_name="Aryan_Kaushik_Certificates.pdf",
            mime="application/pdf"
        )

# ----------------------------------
# CORE CS
# ----------------------------------

st.header("💡 Core Computer Science")

st.markdown("""
- Data Structures and Algorithms
- Database Management Systems
- Operating Systems
- Computer Networks
- Object-Oriented Programming
""")

# ----------------------------------
# ACHIEVEMENTS
# ----------------------------------

st.header("🏆 Achievements")

st.markdown("""
✅ Built Machine Learning projects using Python

✅ Developed AI-powered applications

✅ Hands-on experience with Git & GitHub

✅ Active learner in Machine Learning and Generative AI

✅ Built Streamlit-based applications
""")

# ----------------------------------
# CONTACT
# ----------------------------------

st.header("📬 Contact Me")

with st.form("contact"):

    name = st.text_input("Name")

    email = st.text_input("Email")

    message = st.text_area("Message")

    submit = st.form_submit_button("Send")

    if submit:
        st.success(
            f"Thank you {name}! Your message has been received."
        )

# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("---")

st.markdown("""
<div class="footer">
© 2026 Aryan Kaushik | Data Scientist Portfolio
</div>
""", unsafe_allow_html=True)

