import os
import re
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_from_directory
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from sqlalchemy import inspect, text
from models import (
    db, About, Experience, Skill, Project, Certification,
    Education, LeadershipActivity, ContactInfo, Feedback, ContactMessage
)
from seed_data import seed_portfolio_data
from case_studies import get_case_study

# Initialize Flask App
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-cyber-portfolio-2026')

db_url = os.environ.get('DATABASE_URL', 'sqlite:///db.sqlite')
if db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

app.config['SQLALCHEMY_DATABASE_URI'] = db_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['TEMPLATES_AUTO_RELOAD'] = True

db.init_app(app)

# Auto-initialize database & seed data on startup
with app.app_context():
    db.create_all()
    # Ensure new Project columns exist on pre-existing SQLite databases
    inspector = inspect(db.engine)
    if 'project' in inspector.get_table_names():
        existing_cols = {col['name'] for col in inspector.get_columns('project')}
        for col_name, col_def in [
            ('slug', "VARCHAR(120) DEFAULT ''"),
            ('category', "VARCHAR(120) DEFAULT 'Cybersecurity'"),
            ('year', "VARCHAR(20) DEFAULT '2026'"),
            ('project_type', "VARCHAR(80) DEFAULT 'Personal Project'"),
            ('github_url', "VARCHAR(255) DEFAULT ''"),
            ('live_url', "VARCHAR(255) DEFAULT ''"),
        ]:
            if col_name not in existing_cols:
                db.session.execute(text(f"ALTER TABLE project ADD COLUMN {col_name} {col_def}"))
        db.session.commit()
    seed_portfolio_data()
    # Keep persisted copy free of trainer/teaching phrasing on pre-existing databases
    about_rec = About.query.first()
    if about_rec:
        changed = False
        if about_rec.hero_desc and ('trainer' in about_rec.hero_desc.lower() or 'training' in about_rec.hero_desc.lower()):
            about_rec.hero_desc = "Cyber Security Analyst with hands-on experience across network engineering, threat monitoring, penetration testing, AI/ML integration, and cloud security — defending live infrastructure and building practical security systems."
            changed = True
        if about_rec.bio_paragraph_1 and 'Trainer' in about_rec.bio_paragraph_1:
            about_rec.bio_paragraph_1 = "Cybersecurity Analyst with a Diploma in Computer Science and Engineering (GPA 8.3) and hands-on experience across IT systems, network engineering, cybersecurity, data analytics, AI/ML, and technical documentation."
            changed = True
        if about_rec.bio_paragraph_2 and 'training' in about_rec.bio_paragraph_2.lower():
            about_rec.bio_paragraph_2 = "Currently working at Sortiq Solutions in a hybrid Cyber Security Analyst role — monitoring live network threats with AI/ML models, running VAPT security assessments, and engineering cloud and data workflows."
            changed = True
        if about_rec.focus_areas and 'Training' in about_rec.focus_areas:
            about_rec.focus_areas = about_rec.focus_areas.replace('Security Training', 'AI/ML Security')
            changed = True
        if about_rec.terminal_status and 'training' in about_rec.terminal_status.lower():
            about_rec.terminal_status = "monitoring · analyzing · reporting"
            changed = True
        if changed:
            db.session.commit()
    for exp_rec in Experience.query.all():
        if exp_rec.description and ('training' in exp_rec.description.lower() or 'students' in exp_rec.description.lower()):
            exp_rec.description = (
                exp_rec.description
                .replace("Deliver training to students in data analytics, cybersecurity, AI/ML, data science, and cloud computing", "Engineer data analytics, AI/ML, and cloud security workflows across AWS (EC2, S3, RDS)")
                .replace("model training", "machine learning workflows")
            )
            db.session.commit()
    # Ensure AWS Auto Scaling, AWS Lambda, and AWS IAM exist in Skill table
    existing_skill_names = {s.name for s in Skill.query.all()}
    aws_additions = [
        ("CLOUD & SYSTEMS ADMIN", "AWS Auto Scaling", True, 25),
        ("CLOUD & SYSTEMS ADMIN", "AWS Lambda", True, 26),
        ("CLOUD & SYSTEMS ADMIN", "AWS IAM", True, 27),
    ]
    added_skill = False
    for cat, sname, hl, ordr in aws_additions:
        if sname not in existing_skill_names:
            db.session.add(Skill(category=cat, name=sname, highlight_flag=hl, order=ordr))
            added_skill = True
    if added_skill:
        db.session.commit()

# Optional Gemini AI Setup
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '').strip()
gemini_client = None

if GEMINI_API_KEY:
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        gemini_client = genai
        print("[INFO] Google Gemini AI initialized successfully.")
    except Exception as e:
        print(f"[WARNING] Failed to configure google-generativeai: {e}")


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash("Please authenticate to access the admin console.", "error")
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function


# ==========================================
# PUBLIC PORTFOLIO ROUTE
# ==========================================
@app.route('/')
def home():
    about = About.query.first()
    contact = ContactInfo.query.first()
    experiences = Experience.query.order_by(Experience.order.asc(), Experience.id.asc()).all()
    skills = Skill.query.order_by(Skill.order.asc(), Skill.id.asc()).all()
    projects = Project.query.order_by(Project.order.asc(), Project.id.asc()).all()
    certifications = Certification.query.order_by(Certification.order.asc(), Certification.id.asc()).all()
    educations = Education.query.order_by(Education.order.asc(), Education.id.asc()).all()
    leadership_activities = LeadershipActivity.query.order_by(LeadershipActivity.order.asc(), LeadershipActivity.id.asc()).all()
    feedbacks = Feedback.query.filter_by(approved=True).order_by(Feedback.id.desc()).all()

    # Group skills by category preserving insertion order
    skills_by_category = {}
    for skill in skills:
        skills_by_category.setdefault(skill.category, []).append(skill)

    return render_template(
        'index.html',
        about=about,
        contact=contact,
        experiences=experiences,
        skills_by_category=skills_by_category,
        projects=projects,
        certifications=certifications,
        educations=educations,
        leadership_activities=leadership_activities,
        feedbacks=feedbacks
    )


# ==========================================
# PROJECT CASE STUDY DETAIL ROUTE
# ==========================================
@app.route('/project/<slug>')
def project_detail(slug):
    about = About.query.first()
    projects = Project.query.order_by(Project.order.asc(), Project.id.asc()).all()
    project = next((p for p in projects if p.slug == slug), None)
    if not project:
        flash("Project case study not found.", "error")
        return redirect(url_for('home') + '#work')

    case_study = get_case_study(slug) or {
        "slug": slug,
        "classification": project.project_type or "Personal Project",
        "role": "Developer & Engineer",
        "timeline": project.year or "2026",
        "tagline": project.description,
        "intro": project.description,
        "problem": "Designed to address practical engineering and security workflow challenges.",
        "objectives": [f"Built using {project.tools}."],
        "architecture_steps": [
            {"step": "01", "title": "Implementation", "detail": project.description}
        ],
        "implementation": f"Implemented with {project.tools}.",
        "challenges_solutions": [
            {"challenge": "Delivering reliable execution and clear UX.", "solution": "Modular architecture and iterative testing."}
        ],
        "outcomes": [project.metric or "Published and documented on GitHub."],
        "asset_note": "Project details synchronized from portfolio database."
    }

    idx = projects.index(project)
    next_project = projects[(idx + 1) % len(projects)] if projects else project

    return render_template(
        'project_detail.html',
        about=about,
        project=project,
        case_study=case_study,
        next_project=next_project
    )


# ==========================================
# RESUME DOWNLOAD ROUTE
# ==========================================
@app.route('/download-resume')
def download_resume():
    return send_from_directory('static', 'Avinash_Kumar_Cybersecurity_Resume.pdf', as_attachment=True)


# ==========================================
# ADMIN AUTHENTICATION
# ==========================================
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        admin_user = os.environ.get('ADMIN_USER', 'admin')
        admin_pass = os.environ.get('ADMIN_PASSWORD', 'admin123')

        if username == admin_user and password == admin_pass:
            session['admin_logged_in'] = True
            session.permanent = True
            flash("Welcome to Security Admin Console.", "success")
            return redirect(url_for('admin_dashboard'))
        else:
            flash("Invalid credentials. Access denied.", "error")

    return render_template('login.html')


@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash("Session terminated successfully.", "info")
    return redirect(url_for('admin_login'))


@app.route('/admin')
@login_required
def admin_dashboard():
    about = About.query.first()
    contact = ContactInfo.query.first()
    experiences = Experience.query.order_by(Experience.order.asc(), Experience.id.asc()).all()
    skills = Skill.query.order_by(Skill.order.asc(), Skill.id.asc()).all()
    projects = Project.query.order_by(Project.order.asc(), Project.id.asc()).all()
    certifications = Certification.query.order_by(Certification.order.asc(), Certification.id.asc()).all()
    educations = Education.query.order_by(Education.order.asc(), Education.id.asc()).all()
    leadership_activities = LeadershipActivity.query.order_by(LeadershipActivity.order.asc(), LeadershipActivity.id.asc()).all()
    feedbacks = Feedback.query.order_by(Feedback.id.desc()).all()
    contact_messages = ContactMessage.query.order_by(ContactMessage.id.desc()).all()

    return render_template(
        'admin.html',
        about=about,
        contact=contact,
        experiences=experiences,
        skills=skills,
        projects=projects,
        certifications=certifications,
        educations=educations,
        leadership_activities=leadership_activities,
        feedbacks=feedbacks,
        contact_messages=contact_messages
    )


# ==========================================
# ADMIN CRUD HANDLERS
# ==========================================
@app.route('/admin/about/update', methods=['POST'])
@login_required
def admin_update_about():
    about = About.query.first()
    if not about:
        about = About()
        db.session.add(about)

    about.name = request.form.get('name', about.name)
    about.kicker = request.form.get('kicker', about.kicker)
    about.tagline_main = request.form.get('tagline_main', about.tagline_main)
    about.tagline_accent = request.form.get('tagline_accent', about.tagline_accent)
    about.role_title = request.form.get('role_title', about.role_title)
    about.location = request.form.get('location', about.location)
    about.hero_desc = request.form.get('hero_desc', about.hero_desc)
    about.bio_paragraph_1 = request.form.get('bio_paragraph_1', about.bio_paragraph_1)
    about.bio_paragraph_2 = request.form.get('bio_paragraph_2', about.bio_paragraph_2)
    about.bio_paragraph_3 = request.form.get('bio_paragraph_3', about.bio_paragraph_3)
    about.focus_areas = request.form.get('focus_areas', about.focus_areas)
    about.terminal_whoami = request.form.get('terminal_whoami', about.terminal_whoami)
    about.terminal_role = request.form.get('terminal_role', about.terminal_role)
    about.terminal_tools = request.form.get('terminal_tools', about.terminal_tools)
    about.terminal_status = request.form.get('terminal_status', about.terminal_status)

    db.session.commit()
    flash("About & Profile information updated successfully!", "success")
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/contact/update', methods=['POST'])
@login_required
def admin_update_contact():
    contact = ContactInfo.query.first()
    if not contact:
        contact = ContactInfo()
        db.session.add(contact)

    contact.email = request.form.get('email', contact.email)
    contact.phone = request.form.get('phone', contact.phone)
    contact.location = request.form.get('location', contact.location)
    contact.linkedin_url = request.form.get('linkedin_url', contact.linkedin_url)
    contact.github_url = request.form.get('github_url', contact.github_url)

    db.session.commit()
    flash("Contact and Profile links updated successfully!", "success")
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/<section>/add', methods=['POST'])
@login_required
def admin_add_item(section):
    form = request.form

    if section == 'experience':
        is_curr = form.get('current') == 'true'
        item = Experience(
            role=form.get('role'),
            company=form.get('company'),
            company_url=form.get('company_url', '#'),
            location=form.get('location', ''),
            start_date=form.get('start_date'),
            end_date=form.get('end_date', 'Present'),
            current=is_curr,
            description=form.get('description', ''),
            skills=form.get('skills', '')
        )
    elif section == 'skill':
        hl = form.get('highlight_flag') == 'true'
        item = Skill(
            name=form.get('name'),
            category=form.get('category'),
            highlight_flag=hl
        )
    elif section == 'project':
        title_val = (form.get('title') or '').strip()
        slug_val = re.sub(r'[^a-z0-9]+', '-', title_val.lower()).strip('-')
        item = Project(
            slug=slug_val,
            title=title_val,
            description=form.get('description'),
            tools=form.get('tools', ''),
            metric=form.get('metric', ''),
            category=form.get('category', 'Cybersecurity'),
            year=form.get('year', '2026'),
            project_type=form.get('project_type', 'Personal Project'),
            github_url=form.get('github_url', '').strip(),
            live_url=form.get('live_url', '').strip()
        )
    elif section == 'certification':
        item = Certification(
            title=form.get('title'),
            issuer=form.get('issuer'),
            badge_code=form.get('badge_code', 'CERT'),
            issue_date=form.get('issue_date'),
            expiry_date=form.get('expiry_date', ''),
            cert_id=form.get('cert_id', ''),
            verify_url=form.get('verify_url', '#')
        )
    elif section == 'education':
        item = Education(
            name=form.get('name'),
            org=form.get('org'),
            org_url=form.get('org_url', ''),
            start_date=form.get('start_date'),
            end_date=form.get('end_date'),
            gpa=form.get('gpa', ''),
            grade=form.get('grade', ''),
            courses=form.get('courses', '')
        )
    elif section == 'leadership':
        item = LeadershipActivity(
            title=form.get('title'),
            org=form.get('org'),
            badge_code=form.get('badge_code', 'ACT'),
            description=form.get('description'),
            tags=form.get('tags', '')
        )
    else:
        flash("Unknown section.", "error")
        return redirect(url_for('admin_dashboard'))

    db.session.add(item)
    db.session.commit()
    flash(f"New {section.capitalize()} entry added successfully!", "success")
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/<section>/delete/<int:item_id>', methods=['POST'])
@login_required
def admin_delete_item(section, item_id):
    model_map = {
        'experience': Experience,
        'skill': Skill,
        'project': Project,
        'certification': Certification,
        'education': Education,
        'leadership': LeadershipActivity
    }

    model = model_map.get(section)
    if not model:
        flash("Unknown section.", "error")
        return redirect(url_for('admin_dashboard'))

    item = db.get_or_404(model, item_id)
    db.session.delete(item)
    db.session.commit()
    flash(f"{section.capitalize()} entry deleted successfully.", "success")
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/feedback/delete/<int:item_id>', methods=['POST'])
@app.route('/admin/feedback/delete/<int:feedback_id>', methods=['POST'])
@login_required
def admin_delete_feedback(item_id=None, feedback_id=None):
    target_id = item_id if item_id is not None else feedback_id
    item = db.get_or_404(Feedback, target_id)
    db.session.delete(item)
    db.session.commit()
    flash("Feedback review deleted successfully.", "success")
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/message/delete/<int:item_id>', methods=['POST'])
@app.route('/admin/message/delete/<int:message_id>', methods=['POST'])
@login_required
def admin_delete_message(item_id=None, message_id=None):
    target_id = item_id if item_id is not None else message_id
    item = db.get_or_404(ContactMessage, target_id)
    db.session.delete(item)
    db.session.commit()
    flash("Contact inquiry message deleted.", "success")
    return redirect(url_for('admin_dashboard'))


# ==========================================
# CONTACT EMAIL FORM & FEEDBACK APIS
# ==========================================
@app.route('/api/contact', methods=['POST'])
def api_contact():
    data = request.get_json(silent=True) or request.form
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    subject = data.get('subject', 'Portfolio Contact Inquiry').strip()
    message = data.get('message', '').strip()

    if not name or not email or not message:
        return jsonify({'success': False, 'error': 'Please provide your name, email, and message.'}), 400

    import datetime
    now_str = datetime.datetime.now().strftime("%b %d, %Y %I:%M %p")
    msg = ContactMessage(name=name, email=email, subject=subject, message=message, created_at=now_str)
    db.session.add(msg)
    db.session.commit()
    return jsonify({
        'success': True,
        'message': f'Thank you {name}! Your message has been sent directly to Avinash Kumar.'
    })


@app.route('/api/feedback', methods=['POST'])
def api_feedback():
    data = request.get_json(silent=True) or request.form
    name = (data.get('name') or data.get('author_name') or '').strip()
    role = (data.get('role') or data.get('author_role') or 'Industry Colleague').strip()
    company = data.get('company', '').strip()
    try:
        rating = int(data.get('rating', 5))
    except (ValueError, TypeError):
        rating = 5
    comment = data.get('comment', '').strip()

    if not name or not comment:
        return jsonify({'success': False, 'error': 'Please provide both your name and feedback comments.'}), 400

    import datetime
    now_str = datetime.datetime.now().strftime("%b %Y")
    fb = Feedback(
        name=name,
        role=role,
        company=company,
        rating=max(1, min(5, rating)),
        comment=comment,
        created_at=now_str,
        approved=True
    )
    db.session.add(fb)
    db.session.commit()
    return jsonify({
        'success': True,
        'message': 'Thank you! Your feedback review has been posted.',
        'feedback': fb.to_dict()
    })


# ==========================================
# AI CHATBOT API (GEMINI WITH FALLBACK)
# ==========================================
def build_portfolio_context():
    """Generates structured, comprehensive context of Avinash Kumar's portfolio for the AI."""
    about = About.query.first()
    contact = ContactInfo.query.first()
    experiences = Experience.query.order_by(Experience.order.asc(), Experience.id.asc()).all()
    skills = Skill.query.order_by(Skill.order.asc(), Skill.id.asc()).all()
    projects = Project.query.order_by(Project.order.asc(), Project.id.asc()).all()
    certifications = Certification.query.order_by(Certification.order.asc(), Certification.id.asc()).all()
    educations = Education.query.order_by(Education.order.asc(), Education.id.asc()).all()
    activities = LeadershipActivity.query.order_by(LeadershipActivity.order.asc(), LeadershipActivity.id.asc()).all()

    skills_text = ", ".join([f"{s.name} ({s.category})" for s in skills])

    exp_text = "\n".join([
        f"- {e.role} at {e.company} ({e.start_date} - {e.end_date}, {e.location}):\n  " +
        "\n  ".join([f"• {b}" for b in e.bullets]) +
        f"\n  Skills: {e.skills}"
        for e in experiences
    ])

    proj_text = "\n".join([
        f"- {p.title}: {p.description}\n  Tools: {p.tools} | Result: {p.metric}"
        + (f" | GitHub: {p.github_url}" if p.github_url else "")
        + (f" | Live: {p.live_url}" if p.live_url else "")
        for p in projects
    ])

    cert_text = "\n".join([
        f"- {c.title} by {c.issuer} ({c.date_string}) - ID: {c.cert_id}"
        for c in certifications
    ])

    edu_text = "\n".join([
        f"- {ed.name} at {ed.org} ({ed.start_date} - {ed.end_date}): {ed.gpa} {ed.grade}. Relevant courses: {ed.courses}"
        for ed in educations
    ])

    act_text = "\n".join([
        f"- {a.title} ({a.org}): {a.description} [Tags: {a.tags}]"
        for a in activities
    ])

    return f"""You are AVi, the personal AI Cybersecurity Assistant for Avinash Kumar's portfolio website.
Avinash Kumar is a Cyber Security Analyst and Network Engineer based in {about.location if about else 'Talwara, Punjab, India'}.

PROFILE SUMMARY:
- Current Role: {about.current_role if about else 'Cyber Security Analyst'}
- Headline: {about.role_title if about else 'Cyber Security Analyst & Network Engineer'}
- Bio: {about.bio_paragraph_1 if about else ''} {about.bio_paragraph_2 if about else ''}
- Focus Areas: {', '.join(about.focus_list) if about else 'Threat Monitoring, Network Security, VAPT, AI/ML Security'}
- Active Tools: {about.terminal_tools if about else 'AWS, OWASP ZAP, Burp Suite, Kali Linux'}

EXPERIENCE:
{exp_text}

TECHNICAL SKILLS:
{skills_text}

PROJECTS:
{proj_text}

CERTIFICATIONS:
{cert_text}

EDUCATION:
{edu_text}

LEADERSHIP & EXTRACURRICULAR:
{act_text}

CONTACT:
- Email: {contact.email if contact else 'avinashkumar004004@gmail.com'}
- Phone: {contact.phone if contact else '+91 8437237693'}
- Location: {contact.location if contact else 'Talwara, Punjab, India'}
- LinkedIn: {contact.linkedin_url if contact else ''}
- GitHub: {contact.github_url if contact else ''}

INSTRUCTIONS:
1. Answer the user's question accurately, concisely, and professionally based strictly on Avinash Kumar's background and achievements.
2. If asked what roles he is looking for, emphasize Cybersecurity Analyst, SOC Analyst, Network Security Engineer, VAPT Specialist, or IT Systems Administrator.
3. Be enthusiastic, polite, and technical. Use brief bullet points or bold highlights where appropriate.
4. If a question is completely unrelated to Avinash or cybersecurity/IT, politely pivot back to his skills and portfolio.
"""


def fallback_chat_response(query):
    """Provides a smart rule-based answer using portfolio data when Gemini API is unavailable."""
    q = query.lower()
    about = About.query.first()
    contact = ContactInfo.query.first()
    experiences = Experience.query.all()
    projects = Project.query.all()
    skills = Skill.query.all()
    certs = Certification.query.all()

    if any(k in q for k in ['experience', 'work', 'job', 'sortiq', 'intern']):
        curr_exp = next((e for e in experiences if e.current), experiences[0] if experiences else None)
        reply = (
            f"**Avinash Kumar's Experience Highlights:**\n\n"
            f"• **{curr_exp.role} at {curr_exp.company}** ({curr_exp.start_date} — {curr_exp.end_date}):\n"
            f"  Performs Vulnerability Assessment & Penetration Testing (VAPT), monitors network threats using AI/ML models, and builds cloud security and data analytics workflows.\n\n"
            f"• **Previous Roles**: Cybersecurity with AI/ML Intern at Sortiq Solutions (simulated 10+ network topologies, cutting attack success by 80%), and Python Developer Trainee at TechCadd (built the 'AVi' AI chatbot)."
        )
        return reply

    elif any(k in q for k in ['skill', 'tool', 'technolog', 'stack', 'language']):
        skill_names = [s.name for s in skills if s.highlight_flag][:10]
        reply = (
            f"**Avinash's Core Cybersecurity & Technical Skills:**\n\n"
            f"• **Security & VAPT**: {', '.join(skill_names[:4])}, Kali Linux, OWASP ZAP, Burp Suite, Cisco Packet Tracer.\n"
            f"• **Programming & AI**: Python, NumPy, Pandas, Matplotlib, Streamlit, Flask, Gemini API.\n"
            f"• **Cloud & Systems**: AWS (EC2, S3, RDS, Auto Scaling, Lambda, IAM), Linux & Windows Administration, VMware/Hyper-V.\n"
            f"• **Focus**: Threat monitoring, firewall hardening, network defense simulations, and automated reporting."
        )
        return reply

    elif any(k in q for k in ['project', 'built', 'avi', 'topology', 'lab']):
        proj_titles = [f"• **{p.title}**: {p.description} (*{p.metric}*)" for p in projects]
        reply = "**Key Projects by Avinash:**\n\n" + "\n\n".join(proj_titles)
        return reply

    elif any(k in q for k in ['cert', 'credential', 'license', 'cisco', 'hacker']):
        cert_list = [f"• **{c.title}** ({c.issuer}) — {c.date_string}" for c in certs]
        reply = "**Verified Certifications:**\n\n" + "\n".join(cert_list)
        return reply

    elif any(k in q for k in ['contact', 'email', 'phone', 'hire', 'reach', 'linkedin', 'github', 'location']):
        reply = (
            f"**How to Connect with Avinash Kumar:**\n\n"
            f"• **Email**: [{contact.email}](mailto:{contact.email})\n"
            f"• **Phone**: [{contact.phone}](tel:{contact.phone})\n"
            f"• **Location**: {contact.location}\n"
            f"• **LinkedIn**: [View Profile]({contact.linkedin_url})\n"
            f"• **GitHub**: [View Repositories]({contact.github_url})\n\n"
            f"He is actively open to full-time, hybrid, and remote cybersecurity opportunities!"
        )
        return reply

    elif any(k in q for k in ['education', 'college', 'degree', 'diploma', 'gpa']):
        reply = (
            f"**Educational Background:**\n\n"
            f"• **Diploma in Computer Science & Engineering** (GPA 8.3 · EQF Level 5) from S.A.S.S. Government Polytechnic College, Talwara (2024–2026).\n"
            f"• Coursework includes Network Security, Operating Systems, Data Structures, Cloud Computing (AWS), and Python."
        )
        return reply

    else:
        return (
            f"Hello! Avinash Kumar is a **Cyber Security Analyst and Network Engineer** based in {about.location if about else 'Punjab, India'}.\n\n"
            f"He specializes in **Vulnerability Assessment and Penetration Testing (VAPT)**, **Network Defense**, **Cloud Security (AWS)**, and **AI/ML Security Automation**.\n\n"
            f"Feel free to ask about his experience, top skills, projects like AVi or Cisco simulations, or how to contact him!"
        )


@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.get_json(force=True, silent=True) or {}
    user_message = data.get('message', '').strip()

    if not user_message:
        return jsonify({'error': 'Message cannot be empty.'}), 400

    # 1. Try Gemini API if key is present
    api_key = os.environ.get('GEMINI_API_KEY', '').strip()
    if api_key:
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            context = build_portfolio_context()

            # Use latest Gemini flash models with fallback
            model_candidates = ["gemini-3.6-flash", "gemini-flash-latest", "gemini-2.5-flash", "gemini-1.5-flash"]
            for model_name in model_candidates:
                try:
                    model = genai.GenerativeModel(
                        model_name=model_name,
                        system_instruction=context
                    )
                    response = model.generate_content(user_message)
                    if response and response.text:
                        return jsonify({'reply': response.text.strip()})
                except Exception as model_err:
                    continue
        except Exception as e:
            print(f"[ERROR] Gemini API call failed: {e}")
            # Fall back to structured response below

    # 2. Fallback to smart local response based on database
    reply = fallback_chat_response(user_message)
    return jsonify({'reply': reply})


# ==========================================
# APPLICATION ENTRYPOINT
# ==========================================
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    print(f"[START] Running Avinash Kumar Portfolio on http://0.0.0.0:{port}")
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
