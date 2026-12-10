from models import (
    db, About, Experience, Skill, Project, Certification,
    Education, LeadershipActivity, ContactInfo, Feedback, ContactMessage
)

def seed_portfolio_data():
    """Populates initial database records with Avinash Kumar's complete portfolio data if empty."""
    if About.query.first():
        return  # Database already seeded

    print("[INFO] Seeding initial portfolio data into SQLite...")

    # 1. About Information
    about = About(
        name="Avinash Kumar",
        kicker="SYSTEM STATUS: OPEN TO OPPORTUNITIES",
        tagline_main="Securing networks.",
        tagline_accent="threats",
        role_title="Cyber Security Analyst & Network Engineer",
        hero_desc="Cyber Security Analyst with hands-on experience across network engineering, threat monitoring, penetration testing, AI/ML integration, and cloud security — defending live infrastructure and building practical security systems.",
        bio_paragraph_1="Cybersecurity Analyst with a Diploma in Computer Science and Engineering (GPA 8.3) and hands-on experience across IT systems, network engineering, cybersecurity, data analytics, AI/ML, and technical documentation.",
        bio_paragraph_2="Currently working at Sortiq Solutions in a hybrid Cyber Security Analyst role — monitoring live network threats with AI/ML models, running VAPT security assessments, and engineering cloud and data workflows.",
        bio_paragraph_3="Adaptable, detail-oriented, and quick to learn, with strong analytical, organizational, and communication skills.",
        location="Talwara, Punjab, India",
        current_role="Cyber Security Analyst",
        focus_areas="Threat Monitoring\nNetwork Security\nVulnerability Assessment\nAI/ML Security",
        terminal_whoami="avinash.kumar — cyber_security_analyst",
        terminal_role="Sortiq Solutions Pvt. Ltd. · Mohali · Hybrid",
        terminal_tools="AWS (EC2, S3, RDS), OWASP ZAP, Burp Suite, Kali Linux",
        terminal_status="monitoring · analyzing · reporting"
    )
    db.session.add(about)

    # 2. Contact Information
    contact = ContactInfo(
        email="avinashkumar004004@gmail.com",
        phone="+91 8437237693",
        location="Talwara, Punjab, India",
        linkedin_url="https://www.linkedin.com/in/avinash-kumar-7a394b280/",
        github_url="https://github.com/Avinashkumar-cloud"
    )
    db.session.add(contact)

    # 3. Experience Records
    experiences = [
        Experience(
            role="Cyber Security Analyst",
            company="Sortiq Solutions Pvt. Ltd.",
            company_url="https://sortiqsolutions.com/",
            location="Mohali District, India · Hybrid",
            start_date="May 2026",
            end_date="Present",
            current=True,
            description=(
                "Promoted from Cybersecurity with AI & ML Intern to Cyber Security Analyst\n"
                "Perform Vulnerability Assessment and Penetration Testing (VAPT) across web applications and network environments to identify and remediate security loopholes\n"
                "Engineer data analytics, AI/ML, and cloud security workflows across AWS (EC2, S3, RDS)\n"
                "Monitor and analyze network threats using AI/ML models integrated with computer networks\n"
                "Conduct and document security assessments to identify and mitigate risks, producing comprehensive technical VAPT reports for review"
            ),
            skills="*VAPT, *OWASP ZAP, *Burp Suite, *AWS (EC2, S3, RDS), Threat Monitoring, AI/ML Integration",
            order=1
        ),
        Experience(
            role="Cybersecurity with AI & ML Intern",
            company="Sortiq Solutions Pvt. Ltd.",
            company_url="https://sortiqsolutions.com/",
            location="Chandigarh, India · On-site",
            start_date="Jan 2026",
            end_date="May 2026",
            current=False,
            description=(
                "Monitored network threats using AI/ML models integrated with computer networks\n"
                "Simulated 10+ network topologies in Cisco Packet Tracer, identifying firewall vulnerabilities and creating secure configurations — reduced simulated attack success by 80%\n"
                "Conducted security assessments to identify and mitigate risks\n"
                "Supported web development projects alongside core cybersecurity work"
            ),
            skills="Cisco Packet Tracer, Firewall Hardening, Network Defense",
            order=2
        ),
        Experience(
            role="Python Developer Trainee",
            company="TechCadd",
            company_url="https://ludhiana.techcadd.com/",
            location="Ludhiana, India",
            start_date="Jun 2025",
            end_date="Aug 2026",
            current=False,
            description=(
                "Developed an AI chatbot using Python and machine learning workflows for network automation\n"
                "Built backend logic for data-intensive web applications using Flask\n"
                "Built 'AVi' AI chatbot (Streamlit/Gemini) handling 50+ queries/session for network automation, cutting manual config time by 70%\n"
                "Mastered Python fundamentals applicable to IT automation scripts"
            ),
            skills="Python, *NumPy, *Pandas, *Matplotlib, *Seaborn, Streamlit, Gemini API, Flask",
            order=3
        ),
        Experience(
            role="Web Developer (Trainee)",
            company="S.A.S.S. Government Polytechnic",
            company_url="https://www.gpctalwara.org.in/",
            location="Talwara, India",
            start_date="Jan 2024",
            end_date="Jun 2024",
            current=False,
            description=(
                "Created responsive web applications using HTML, CSS, PHP, JavaScript\n"
                "Implemented server-side integration for IT project deployments"
            ),
            skills="HTML5, CSS3, JavaScript, PHP",
            order=4
        )
    ]
    for exp in experiences:
        db.session.add(exp)

    # 4. Skills
    skills_data = [
        # NETWORKING & SECURITY
        ("NETWORKING & SECURITY", "Cybersecurity Analysis", True, 1),
        ("NETWORKING & SECURITY", "VAPT", True, 2),
        ("NETWORKING & SECURITY", "OWASP ZAP", False, 3),
        ("NETWORKING & SECURITY", "Burp Suite", False, 4),
        ("NETWORKING & SECURITY", "Cisco Packet Tracer", False, 5),
        ("NETWORKING & SECURITY", "Firewall Implementation", False, 6),
        ("NETWORKING & SECURITY", "Network Virtualization", False, 7),
        ("NETWORKING & SECURITY", "Kali Linux", False, 8),
        ("NETWORKING & SECURITY", "VMware / Hyper-V", False, 9),

        # PROGRAMMING & DATA SCIENCE
        ("PROGRAMMING & DATA SCIENCE", "Python", True, 10),
        ("PROGRAMMING & DATA SCIENCE", "NumPy", True, 11),
        ("PROGRAMMING & DATA SCIENCE", "Pandas", True, 12),
        ("PROGRAMMING & DATA SCIENCE", "Matplotlib", True, 13),
        ("PROGRAMMING & DATA SCIENCE", "Seaborn", True, 14),
        ("PROGRAMMING & DATA SCIENCE", "Machine Learning", False, 15),
        ("PROGRAMMING & DATA SCIENCE", "Artificial Intelligence", False, 16),
        ("PROGRAMMING & DATA SCIENCE", "SQL", False, 17),
        ("PROGRAMMING & DATA SCIENCE", "PHP", False, 18),
        ("PROGRAMMING & DATA SCIENCE", "HTML & CSS", False, 19),
        ("PROGRAMMING & DATA SCIENCE", "Shell Scripting", False, 20),

        # CLOUD & SYSTEMS ADMIN
        ("CLOUD & SYSTEMS ADMIN", "AWS Cloud", True, 21),
        ("CLOUD & SYSTEMS ADMIN", "Amazon EC2", True, 22),
        ("CLOUD & SYSTEMS ADMIN", "Amazon S3", True, 23),
        ("CLOUD & SYSTEMS ADMIN", "Amazon RDS", True, 24),
        ("CLOUD & SYSTEMS ADMIN", "AWS Auto Scaling", True, 25),
        ("CLOUD & SYSTEMS ADMIN", "AWS Lambda", True, 26),
        ("CLOUD & SYSTEMS ADMIN", "AWS IAM", True, 27),
        ("CLOUD & SYSTEMS ADMIN", "Linux Administration", False, 28),
        ("CLOUD & SYSTEMS ADMIN", "Windows Administration", False, 29),
        ("CLOUD & SYSTEMS ADMIN", "VMware / Hyper-V", False, 30),
        ("CLOUD & SYSTEMS ADMIN", "IT Helpdesk Management", False, 31),
        ("CLOUD & SYSTEMS ADMIN", "System Troubleshooting", False, 32),
        ("CLOUD & SYSTEMS ADMIN", "OS Installation", False, 33),

        # CORE COMPETENCIES
        ("CORE COMPETENCIES", "Leadership", True, 34),
        ("CORE COMPETENCIES", "Critical Thinking", False, 35),
        ("CORE COMPETENCIES", "Communication", False, 36),
        ("CORE COMPETENCIES", "Problem Solving", False, 37),
        ("CORE COMPETENCIES", "Technical Documentation", False, 38)
    ]
    for cat, name, hl, ordr in skills_data:
        db.session.add(Skill(category=cat, name=name, highlight_flag=hl, order=ordr))

    # 5. Projects
    projects = [
        Project(
            slug="certiva-visual-labs",
            title="Certiva Visual Labs",
            description="Interactive cybersecurity visual labs featuring consoles for Wazuh XDR/SIEM, Splunk Enterprise SIEM, Suricata IDS/IPS, OPNsense Firewall, Cisco Packet Tracer, and dynamic attack & SOAR bots.",
            tools="Python, Docker, HTML/CSS, Wazuh, Splunk, Suricata, OPNsense",
            metric="6+ interactive SIEM, XDR & attack simulation labs",
            category="Cybersecurity, Network Engineering, Cloud & Infrastructure",
            year="2026",
            project_type="Live Educational Platform",
            github_url="https://github.com/Avinashkumar-cloud/certiva_visual_labs",
            live_url="https://certiva-visual-labs.onrender.com",
            order=1
        ),
        Project(
            slug="certiva-practice-terminal",
            title="Certiva Practice Terminal",
            description="Standalone all-in-one practice terminal & CLI microservice supporting Python/AI libraries, sandboxed Linux/Bash, PowerShell, SQLite SQL sandbox, and security CLIs (nmap, tshark, wazuh-logtest, suricata).",
            tools="Python, FastAPI, Docker, SQLite, Bash, PowerShell, Nmap",
            metric="5-in-1 multi-runtime security & data CLI sandbox",
            category="Software Development, Cybersecurity, Cloud & Infrastructure",
            year="2026",
            project_type="Live Microservice",
            github_url="https://github.com/Avinashkumar-cloud/certiva_terminal",
            live_url="https://certiva-practice-terminal-production.up.railway.app/",
            order=2
        ),
        Project(
            slug="secura-os",
            title="Secura OS",
            description="Curated Debian 12-based cybersecurity education and authorized-testing operating system featuring scope-validated tooling, structured JSONL audit logging, and rootless Podman isolated labs.",
            tools="Python, Debian 12, XFCE, Podman, JSONL Audit",
            metric="Scope-enforced & audit-logged security OS",
            category="Cybersecurity, Cloud & Infrastructure, Software Development",
            year="2026",
            project_type="System Architecture",
            github_url="https://github.com/Avinashkumar-cloud/SecuraOs",
            live_url="",
            order=3
        ),
        Project(
            slug="healthlake-payer-etl",
            title="HealthLake Payer ETL & Governance",
            description="Enterprise healthcare payer data engineering & governance platform modeling Trizetto Facets workflows across Bronze, Silver (DQ & Quarantine), and Gold marts with STTM and DuckDB SQL Workbench.",
            tools="Python, Streamlit, DuckDB, Pandas, Plotly, SQLite",
            metric="8-rule DQ scorecard · Medallion ETL & Sankey lineage",
            category="Data Engineering, Software Development",
            year="2026",
            project_type="Personal Engineering Project",
            github_url="https://github.com/Avinashkumar-cloud/HealthLake-Payer-ETL-Governance",
            live_url="",
            order=4
        ),
        Project(
            slug="datamind-ai",
            title="DataMind AI — SaaS CSV Analyzer",
            description="Full-stack Streamlit SaaS CSV analyzer chatbot featuring user authentication, persistent SQLite analysis history, interactive Plotly visualizations, and OpenAI / local Ollama prompt understanding.",
            tools="Python, Streamlit, Pandas, Plotly, SQLite, OpenAI, Ollama",
            metric="End-to-end SaaS workspace with saved query history",
            category="Artificial Intelligence, Data Engineering, Software Development",
            year="2026",
            project_type="Live Application",
            github_url="https://github.com/Avinashkumar-cloud/Data-Mind-AI",
            live_url="https://data-mind-ai-sqj3.onrender.com",
            order=5
        ),
        Project(
            slug="iso-27001-compliance",
            title="ISO 27001 Compliance & Audit Platform",
            description="Web-based ISO/IEC 27001 Information Security Management System (ISMS) compliance, risk assessment, and security control audit tracking application.",
            tools="Python, ISO/IEC 27001, Risk Assessment, GRC, Web Security",
            metric="ISMS control mapping & compliance tracking",
            category="Cybersecurity, Software Development",
            year="2026",
            project_type="Live Application",
            github_url="https://github.com/Avinashkumar-cloud",
            live_url="https://iso27001-w57o.onrender.com",
            order=6
        ),
        Project(
            slug="avi-ai-chatbot",
            title="AVi — AI Chatbot",
            description="A production-ready AI data analytics & network automation chatbot built with Streamlit and Google Gemini API, featuring custom UI, data processing, and responsive visualizations.",
            tools="Python, NumPy, Pandas, Matplotlib, Seaborn, Streamlit, Gemini API",
            metric="↓ 70% manual config time · 50+ queries/session",
            category="Artificial Intelligence, Network Engineering",
            year="2025",
            project_type="Personal Project",
            github_url="https://github.com/Avinashkumar-cloud/Project_Chatbot",
            live_url="https://avinashkumar-cloud.github.io/Project_Chatbot/",
            order=7
        ),
        Project(
            slug="network-topology-simulation",
            title="Network Topology Simulation",
            description="Simulated 10+ complex network topologies in Cisco Packet Tracer to identify firewall vulnerabilities, design secure routing, and mitigate enterprise threats.",
            tools="Cisco Packet Tracer, Firewall, ACLs",
            metric="↓ 80% simulated attack success rate",
            category="Network Engineering, Cybersecurity",
            year="2026",
            project_type="Simulation Lab",
            github_url="https://github.com/Avinashkumar-cloud/firewall_project",
            live_url="",
            order=8
        ),
        Project(
            slug="vulnerability-assessment-lab",
            title="Vulnerability Assessment Lab",
            description="Conducted end-to-end security audits using OWASP ZAP and Burp Suite across web applications to detect OWASP Top 10 risks and produce actionable security reports.",
            tools="OWASP ZAP, Burp Suite, Kali Linux",
            metric="Comprehensive risk reporting & remediation",
            category="Cybersecurity",
            year="2026",
            project_type="Educational & Audit Lab",
            github_url="https://github.com/Avinashkumar-cloud",
            live_url="",
            order=9
        )
    ]
    for proj in projects:
        db.session.add(proj)

    # 6. Certifications
    certifications = [
        Certification(
            title="Ethical Hacker",
            issuer="Cisco Networking Academy",
            badge_code="EH",
            issue_date="Aug 2026",
            expiry_date="Mar 2036",
            cert_id="09fcc1e5-980f-42fd-ac7e-8a624beb3be3",
            verify_url="https://www.netacad.com/recognitions/verify/09fcc1e5-980f-42fd-ac7e-8a624beb3be3",
            order=1
        ),
        Certification(
            title="Network Support & Security",
            issuer="Cisco Networking Academy",
            badge_code="NS",
            issue_date="Aug 2026",
            expiry_date="Jan 2030",
            cert_id="b1120aca-a3bb-4c89-a998-62af84c89b10",
            verify_url="https://www.netacad.com/recognitions/verify/b1120aca-a3bb-4c89-a998-62af84c89b10",
            order=2
        ),
        Certification(
            title="English for IT 1",
            issuer="OpenEDG",
            badge_code="EN",
            issue_date="Aug 2026",
            expiry_date="Dec 2035",
            cert_id="ebd235f6-d988-4860-a36e-1dadf6283ca8",
            verify_url="https://www.netacad.com/recognitions/verify/ebd235f6-d988-4860-a36e-1dadf6283ca8",
            order=3
        ),
        Certification(
            title="Python, HTML, CSS, ATI",
            issuer="TechCadd Computer Education",
            badge_code="PY",
            issue_date="Jul 2025",
            expiry_date="",
            cert_id="2021405357",
            verify_url="https://www.techcaddcomputerinstitute.com",
            order=4
        )
    ]
    for cert in certifications:
        db.session.add(cert)

    # 7. Education
    educations = [
        Education(
            name="Diploma in Computer Science and Engineering",
            org="S.A.S.S. Government Polytechnic College, Talwara",
            org_url="https://www.gpctalwara.org.in/",
            start_date="Jul 2024",
            end_date="Jun 2026",
            grade="EQF Level 5",
            gpa="GPA 8.3",
            courses="Data Structures & Algorithms, Computer Networks and Security, Computer Architecture, Operating Systems, Java, C, Digital Electronics, Cloud Computing (AWS EC2, S3, RDS), PHP, Python Programming, Artificial Intelligence, IoT, Open Source Technology.",
            order=1
        ),
        Education(
            name="Senior Secondary (Non-Medical)",
            org="PM Shri Senior Secondary School, Datarpur",
            org_url="",
            start_date="Apr 2021",
            end_date="May 2022",
            grade="Grade A · EQF Level 4",
            gpa="",
            courses="",
            order=2
        ),
        Education(
            name="Matriculation",
            org="Govt Model High School, Talwara",
            org_url="",
            start_date="Apr 2019",
            end_date="Apr 2020",
            grade="Grade A+ · EQF Level 3",
            gpa="",
            courses="",
            order=3
        )
    ]
    for edu in educations:
        db.session.add(edu)

    # 8. Leadership Activities
    activities = [
        LeadershipActivity(
            title="Joint Secretary — Student Council",
            org="Student Governance & Campus Leadership",
            badge_code="JS",
            description="Led key student initiatives, organized campus events, and represented student body perspectives directly within college administration.",
            tags="*Leadership, Student Council",
            order=1
        ),
        LeadershipActivity(
            title="NSS Volunteer",
            org="National Service Scheme (NSS)",
            badge_code="NSS",
            description="Actively participated in community development, social outreach programs, environmental sanitation drives, and public awareness campaigns.",
            tags="*Community Service, Social Outreach",
            order=2
        ),
        LeadershipActivity(
            title="BBMB Independence Day Honors",
            org="Chief Engineer, Bhakra Beas Management Board",
            badge_code="BBMB",
            description="Awarded three Independence Day Celebration Certificates by the Chief Engineer, BBMB, honoring exemplary contribution, civic participation, and discipline.",
            tags="*3× Certificates, Civic Award",
            order=3
        ),
        LeadershipActivity(
            title="Blood Donation Certificate",
            org="Voluntary Community Health Drive",
            badge_code="BD",
            description="Certified voluntary blood donor contributing to regional health drives and community emergency medical support.",
            tags="*Blood Donor, Humanitarian",
            order=4
        ),
        LeadershipActivity(
            title="College Volleyball Player",
            org="Inter-College Athletics",
            badge_code="VB",
            description="Active college-level player demonstrating athletic teamwork, competitive stamina, and tactical on-court coordination.",
            tags="*Volleyball, Team Athletics",
            order=5
        )
    ]
    # 9. Initial Feedback / Endorsements
    feedbacks = [
        Feedback(
            name="Rohit Sharma",
            role="Lead Security Architect",
            company="Sortiq Solutions",
            rating=5,
            comment="Avinash has exceptional hands-on skills in network security hardening and VAPT audits. His simulated topologies and automated reporting significantly strengthened our threat defense posture.",
            created_at="Aug 2026",
            approved=True
        ),
        Feedback(
            name="Priya Patel",
            role="Senior Python Developer",
            company="TechCadd",
            rating=5,
            comment="Trained with Avinash on Python & Network Automation modules. His technical clarity, patience, and ability to break down complex security tools are outstanding.",
            created_at="Jul 2026",
            approved=True
        ),
        Feedback(
            name="Gurpreet Singh",
            role="Department Head",
            company="S.A.S.S. Govt. Polytechnic",
            rating=5,
            comment="An exemplary student leader (Joint Secretary of Student Council) and dedicated cybersecurity analyst. Avinash brings rigor, discipline, and strong analytical problem-solving to every challenge.",
            created_at="Jun 2026",
            approved=True
        )
    ]
    for fb in feedbacks:
        db.session.add(fb)

    db.session.commit()
    print("[SUCCESS] Initial portfolio data seeded successfully.")
