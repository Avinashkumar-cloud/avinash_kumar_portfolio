# Generate standard PDF 1.4 for Avinash Kumar Resume
def create_resume_pdf(filename="static/Avinash_Kumar_Cybersecurity_Resume.pdf"):
    content = """BT
/F1 20 Tf
50 780 Td
(AVINASH KUMAR) Tj
ET
BT
/F2 11 Tf
50 760 Td
(Cyber Security Analyst & Network Engineer | Talwara, Punjab, India) Tj
ET
BT
/F2 10 Tf
50 745 Td
(Email: avinashkumar004004@gmail.com | Phone: +91 8437237693 | GitHub: Avinashkumar-cloud) Tj
ET

0.5 w
0.2 0.2 0.2 RG
50 735 m 550 735 l S

BT
/F1 13 Tf
50 715 Td
(PROFESSIONAL SUMMARY) Tj
ET
BT
/F2 10 Tf
50 698 Td
(IT-trained Cybersecurity Analyst with hands-on experience in threat monitoring, network defense,) Tj
50 684 Td
(Vulnerability Assessment & Penetration Testing (VAPT), and cloud infrastructure administration.) Tj
ET

BT
/F1 13 Tf
50 660 Td
(WORK EXPERIENCE) Tj
ET
BT
/F1 11 Tf
50 642 Td
(Sortiq Solutions Pvt. Ltd. - Cyber Security Analyst (May 2026 - Present)) Tj
ET
BT
/F2 9 Tf
60 628 Td
(- Perform VAPT audits across web apps and network topologies using OWASP ZAP & Burp Suite.) Tj
60 615 Td
(- Monitor network threats using AI/ML integrated defense models on AWS (EC2, S3, RDS).) Tj
60 602 Td
(- Train student cohorts in data analytics, cloud computing, and cybersecurity principles.) Tj
ET

BT
/F1 11 Tf
50 580 Td
(Sortiq Solutions Pvt. Ltd. - Cybersecurity with AI & ML Intern (Jan 2026 - May 2026)) Tj
ET
BT
/F2 9 Tf
60 566 Td
(- Simulated 10+ network topologies in Cisco Packet Tracer; cut attack success rate by 80%.) Tj
60 553 Td
(- Hardened firewall configs and access control lists (ACLs) against simulated intrusion.) Tj
ET

BT
/F1 11 Tf
50 532 Td
(TechCadd - Python Developer Trainee (Jun 2025 - Aug 2026)) Tj
ET
BT
/F2 9 Tf
60 518 Td
(- Built 'AVi' AI Chatbot using Streamlit & Gemini API for network configuration automation.) Tj
60 505 Td
(- Reduced manual config duration by 70%, handling 50+ queries per session.) Tj
ET

BT
/F1 13 Tf
50 480 Td
(EDUCATION) Tj
ET
BT
/F1 11 Tf
50 464 Td
(Diploma in Computer Science & Engineering - S.A.S.S. Govt. Polytechnic (2024 - 2026)) Tj
ET
BT
/F2 9 Tf
50 450 Td
(GPA: 8.3 / 10 | EQF Level 5 | Relevant Coursework: Computer Networks, VAPT, Operating Systems, AWS) Tj
ET

BT
/F1 13 Tf
50 425 Td
(TECHNICAL SKILLS) Tj
ET
BT
/F2 9 Tf
50 409 Td
(Security & Tools: VAPT, OWASP ZAP, Burp Suite, Kali Linux, Cisco Packet Tracer, Firewalls, Wireshark) Tj
50 395 Td
(Languages & Cloud: Python, Flask, Streamlit, SQL, AWS (EC2, S3, RDS), Linux Administration) Tj
ET

BT
/F1 13 Tf
50 370 Td
(CERTIFICATIONS) Tj
ET
BT
/F2 9 Tf
50 354 Td
(- Cisco Networking Academy: Ethical Hacker (ID: 09fcc1e5-980f-42fd-ac7e-8a624beb3be3)) Tj
50 341 Td
(- Cisco Networking Academy: Network Support & Security (ID: b1120aca-a3bb-4c89-a998-62af84c89b10)) Tj
50 328 Td
(- OpenEDG: English for IT 1 (ID: ebd235f6-d988-4860-a36e-1dadf6283ca8)) Tj
50 315 Td
(- TechCadd: Python, HTML, CSS, ATI (ID: 2021405357)) Tj
ET
"""
    stream = content.encode('latin-1')
    stream_len = len(stream)
    
    objects = []
    objects.append(b'1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n')
    objects.append(b'2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n')
    objects.append(b'3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> >>\nendobj\n')
    objects.append(f'4 0 obj\n<< /Length {stream_len} >>\nstream\n'.encode('latin-1') + stream + b'\nendstream\nendobj\n')
    objects.append(b'5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>\nendobj\n')
    objects.append(b'6 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n')

    pdf = b'%PDF-1.4\n'
    offsets = []
    for obj in objects:
        offsets.append(len(pdf))
        pdf += obj

    xref_offset = len(pdf)
    pdf += f'xref\n0 {len(objects) + 1}\n0000000000 65535 f \n'.encode('latin-1')
    for off in offsets:
        pdf += f'{off:010d} 00000 n \n'.encode('latin-1')

    pdf += f'trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF'.encode('latin-1')

    with open(filename, 'wb') as f:
        f.write(pdf)
    print(f"Generated {filename}")

if __name__ == '__main__':
    create_resume_pdf()
