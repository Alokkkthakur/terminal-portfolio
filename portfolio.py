import streamlit as st

st.set_page_config(
    page_title="Alok Kumar - Software Engineer", 
    page_icon="💻", 
    layout="wide"
)

# Header
col1, col2 = st.columns([1, 3])
with col1:
    st.image("https://github.com/AlokKKumar.png", width=150)  # GitHub DP aa jayegi
with col2:
    st.title("Alok Kumar")
    st.subheader("B.Tech CSE | MERN Stack & AI/ML Developer")
    st.write("📧 alokk001983@gmail.com | 📱 +91-9798449523 | 📍 Mohali, Punjab")
    st.write("💼 [LinkedIn](https://linkedin.com/in/alok-kumar) | 💻 [GitHub](https://github.com/AlokKKumar)")

st.markdown("---")

# About
st.markdown("### 👨‍💻 PROFESSIONAL SUMMARY")
st.write("""
B.Tech Computer Science student at CGC University with CGPA 7.55/10. 
Specialized in MERN Stack development and AI/ML. Certified in Neural Networks & Deep Learning. 
Solved 100+ DSA problems on LeetCode. Built and deployed 3+ full-stack projects.
""")

# 2 Columns Layout
col1, col2 = st.columns([2, 1])

with col1:
    # Projects - Sabse Important
    st.markdown("### 🚀 FEATURED PROJECTS")
    
    st.markdown("#### 1. Interactive Terminal Portfolio | Python, Streamlit")
    st.write("- Engineered Linux-style interactive web terminal with 10+ custom shell commands")
    st.write("- Implemented real-time input handling and session state management")
    st.write("🔗 [Live Demo](#) | [GitHub](https://github.com/AlokKKumar)")
    st.write("")
    
    st.markdown("#### 2. ATS Resume Score Checker | Python, Streamlit, AI")
    st.write("- Applied neural network concepts for semantic keyword matching using NLP")
    st.write("- Built scalable web app to analyze resumes against job descriptions with 90% accuracy")
    st.write("- Deployed on Streamlit Community Cloud with CI/CD pipeline")
    st.write("🔗 [Live Demo](#) | [GitHub](https://github.com/AlokKKumar)")
    st.write("")
    
    st.markdown("#### 3. Dijkstra's Algorithm Visualizer | React.js, JavaScript")
    st.write("- Developed interactive visualization for weighted graphs with real-time updates")
    st.write("- Implemented efficient shortest path computation using priority queue")
    st.write("🔗 [Live Demo](#) | [GitHub](https://github.com/AlokKKumar)")
    
    st.markdown("---")
    
    # Education
    st.markdown("### 🎓 EDUCATION")
    st.write("**B.Tech - Computer Science & Engineering**")
    st.write("CGC University, Mohali | 2023 - 2027 | **CGPA: 7.55/10**")
    st.write("")
    st.write("**Relevant Coursework:** Data Structures, Algorithms, DBMS, OS, Computer Networks, AI/ML")

with col2:
    # Skills
    st.markdown("### 🛠️ TECHNICAL SKILLS")
    st.write("**Languages**")
    st.code("JavaScript, Python, Java, C++, HTML, CSS")
    st.write("**Frontend**")
    st.code("React.js, Streamlit, Tailwind CSS")
    st.write("**Backend**")
    st.code("Node.js, Express.js, REST APIs")
    st.write("**Database**")
    st.code("MongoDB, MySQL")
    st.write("**AI/ML**")
    st.code("Neural Networks, Deep Learning, Pandas, NumPy")
    st.write("**Tools**")
    st.code("Git, GitHub, VS Code, Postman, Linux")
    
    st.markdown("---")
    
    # Achievements
    st.markdown("### 🏆 ACHIEVEMENTS")
    st.write("✅ 100+ LeetCode Problems")
    st.write("✅ Neural Networks Certified - DeepLearning.AI")
    st.write("✅ AWS Data Engineering Graduate")
    st.write("✅ Oracle PL/SQL Certified")
    
    st.markdown("---")
    
    # Contact
    st.markdown("### 📞 CONTACT")
    st.write("📧 alokk001983@gmail.com")
    st.write("📱 +91-9798449523")
    st.write("📍 Mohali, Punjab")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #666;'>© 2026 Alok Kumar | Built with Streamlit & Python</p>", unsafe_allow_html=True)