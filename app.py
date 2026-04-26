import streamlit as st

st.set_page_config(page_title="Alok Kumar | Portfolio", page_icon="💻", layout="wide")

# Terminal CSS
st.markdown("""
<style>
    .main { background-color: #0c0c0c; }
    .stApp { background-color: #0c0c0c; }
    h1, h2, h3 { color: #00ff41 !important; font-family: 'Consolas', monospace !important; }
    p, li { color: #00ff41 !important; font-family: 'Consolas', monospace !important; }
    .stSelectbox label { color: #00ff41 !important; font-family: 'Consolas', monospace !important; }
    div[data-baseweb="select"] > div { background-color: #1a1a1a !important; color: #00ff41 !important; }
    .terminal-box { 
        background-color: #000000; 
        border: 1px solid #00ff41; 
        padding: 20px; 
        border-radius: 5px;
        font-family: 'Consolas', monospace;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("# 💻 alok@portfolio:~$ ")
st.markdown("```\nWelcome to Alok Kumar's Interactive Terminal Portfolio v2.0\nType 'help' to see available commands\n```")
st.markdown("---")

col1, col2 = st.columns([1, 3])

with col1:
    command = st.selectbox("alok@portfolio:~$ ", 
        ["help", "whoami", "skills", "projects", "education", "contact", "achievements"])

with col2:
    st.markdown('<div class="terminal-box">', unsafe_allow_html=True)
    
    if command == "help":
        st.code("""
Available Commands:
  whoami       - About Alok Kumar
  skills       - Technical expertise 
  projects     - Notable projects with GitHub
  education    - Academic background
  contact      - Get in touch
  achievements - Key highlights
        """, language="bash")

    elif command == "whoami":
        st.markdown("### >>> USER: ALOK KUMAR")
        st.write("🎯 **Aspiring Software Engineer** | Core Java + OOPs Specialist")
        st.write("🏆 **AWS Academy Graduate** in Data Engineering | CGC University, Mohali")
        st.write("💡 **Problem Solver:** 60+ DSA problems on LeetCode & HackerRank")
        st.write("📊 **CGPA:** 7.55/10 | B.Tech AI & Data Science | 2023-2027")

    elif command == "skills":
        st.markdown("### >>> TECHNICAL ARSENAL")
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("""
            **☕ Core Java**
            - OOPs: Inheritance, Polymorphism, Encapsulation
            - Collections Framework & Generics
            - Exception Handling & Custom Exceptions
            - Multithreading & Concurrency
            - JDBC & File I/O
            """)
        with col_b:
            st.markdown("""
            **🛠️ Tools & Databases**
            - Git, GitHub, Maven
            - MySQL, PL/SQL, Oracle
            - JUnit, IntelliJ, VS Code
            - Python, C++, JavaScript
            - Data Structures & Algorithms
            """)

    elif command == "projects":
        st.markdown("### >>> PROJECT SHOWCASE")
        
        st.markdown("**1. Dijkstra's Algorithm Visualizer | Java, OOPs**")
        st.write("→ Implemented shortest path using PriorityQueue & Collections Framework")
        st.write("→ Applied: Encapsulation, Inheritance | Time Complexity: O((V+E)logV)")
        st.write("→ GitHub: https://github.com/Alokkkthakur/dijkstra-java")
        st.markdown("---")
        
        st.markdown("**2. Interactive Terminal Portfolio | Python, Streamlit**")
        st.write("→ Built using Command Pattern & Exception Handling")
        st.write("→ Demonstrates: Clean Code, OOPs, Error Handling")
        st.write("→ Deployed on Streamlit Cloud")
        st.markdown("---")
        
        st.markdown("**3. Database Management System | MySQL, PL/SQL**")
        st.write("→ Oracle Academy certified with stored procedures & triggers")
        st.write("→ Normalized database design with indexing")

    elif command == "education":
        st.markdown("### >>> ACADEMIC RECORD")
        st.write("🎓 **B.Tech - Artificial Intelligence & Data Science**")
        st.write("📍 Chandigarh Group of Colleges, University, Mohali")
        st.write("📅 2023 - 2027 | **CGPA: 7.55/10**")
        st.write("📜 **Certifications:** AWS Data Engineering, Oracle Database")

    elif command == "contact":
        st.markdown("### >>> CONNECT WITH ME")
        st.write("📧 **Email:** alokk001983@gmail.com")
        st.write("📱 **Phone:** +91-9798469523")
        st.write("💻 **GitHub:** https://github.com/Alokkkthakur")
        st.write("🔗 **LinkedIn:** https://linkedin.com/in/alok-kumar")
        st.success("Open to Software Engineering Intern opportunities!")

    elif command == "achievements":
        st.markdown("### >>> KEY HIGHLIGHTS")
        st.write("✅ **Strong Core Java Foundation** - OOPs, Collections, Multithreading")
        st.write("✅ **Exception Handling** - Try-catch blocks, custom exceptions, robust code")
        st.write("✅ **Clean Code Practices** - Follows SOLID principles & design patterns")
        st.write("✅ **AWS & Oracle Certified** - Data Engineering + Database Management")
        st.write("✅ **Active Problem Solver** - 60+ DSA problems solved")
        st.balloons()
        st.write("**Ready to contribute and learn!** 🚀")
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.caption("Built with ❤️ using Python & Streamlit | © 2026 Alok Kumar")