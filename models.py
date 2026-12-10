import json
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class About(db.Model):
    __tablename__ = 'about'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), default="Avinash Kumar")
    kicker = db.Column(db.String(120), default="SYSTEM STATUS: OPEN TO OPPORTUNITIES")
    tagline_main = db.Column(db.String(255), default="Securing networks.")
    tagline_accent = db.Column(db.String(120), default="threats")
    role_title = db.Column(db.String(255), default="Cyber Security Analyst & Network Engineer")
    hero_desc = db.Column(db.Text, default="IT-trained security analyst and trainer with hands-on experience across network engineering, threat monitoring, penetration testing, and cloud security — currently training the next generation of analysts while defending live infrastructure.")
    bio_paragraph_1 = db.Column(db.Text)
    bio_paragraph_2 = db.Column(db.Text)
    bio_paragraph_3 = db.Column(db.Text)
    location = db.Column(db.String(120), default="Talwara, Punjab, India")
    current_role = db.Column(db.String(120), default="Cyber Security Analyst")
    focus_areas = db.Column(db.Text, default="Threat Monitoring\nNetwork Security\nVulnerability Assessment\nSecurity Training")
    terminal_whoami = db.Column(db.String(255), default="avinash.kumar — cyber_security_analyst")
    terminal_role = db.Column(db.String(255), default="Sortiq Solutions Pvt. Ltd. · Mohali · Hybrid")
    terminal_tools = db.Column(db.String(255), default="AWS (EC2, S3, RDS), OWASP ZAP, Burp Suite, Kali Linux")
    terminal_status = db.Column(db.String(255), default="monitoring · training · reporting")

    @property
    def focus_list(self):
        if not self.focus_areas:
            return []
        return [item.strip() for item in self.focus_areas.split("\n") if item.strip()]

    def to_dict(self):
        return {
            "name": self.name,
            "role_title": self.role_title,
            "hero_desc": self.hero_desc,
            "bio": f"{self.bio_paragraph_1 or ''} {self.bio_paragraph_2 or ''} {self.bio_paragraph_3 or ''}".strip(),
            "location": self.location,
            "current_role": self.current_role,
            "focus_areas": self.focus_list,
            "active_tools": self.terminal_tools,
            "status": self.terminal_status
        }


class Experience(db.Model):
    __tablename__ = 'experience'
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(150), nullable=False)
    company = db.Column(db.String(150), nullable=False)
    company_url = db.Column(db.String(255), default="#")
    location = db.Column(db.String(150), default="")
    start_date = db.Column(db.String(50), nullable=False)
    end_date = db.Column(db.String(50), default="Present")
    current = db.Column(db.Boolean, default=False)
    description = db.Column(db.Text, nullable=False)  # Stored as newline-separated bullets
    skills = db.Column(db.String(255), default="")    # Stored as comma-separated tags
    order = db.Column(db.Integer, default=0)

    @property
    def bullets(self):
        if not self.description:
            return []
        return [b.strip() for b in self.description.split("\n") if b.strip()]

    @property
    def skills_list(self):
        if not self.skills:
            return []
        items = []
        for s in self.skills.split(","):
            s_clean = s.strip()
            if s_clean:
                is_hl = s_clean.startswith("*")
                items.append({
                    "name": s_clean.lstrip("*"),
                    "highlight": is_hl
                })
        return items

    def to_dict(self):
        return {
            "role": self.role,
            "company": self.company,
            "location": self.location,
            "dates": f"{self.start_date} — {self.end_date}",
            "bullets": self.bullets,
            "skills": [s["name"] for s in self.skills_list]
        }


class Skill(db.Model):
    __tablename__ = 'skill'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)  # e.g., NETWORKING & SECURITY
    highlight_flag = db.Column(db.Boolean, default=False)
    order = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "highlight": self.highlight_flag
        }


class Project(db.Model):
    __tablename__ = 'project'
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(120), default="")
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    tools = db.Column(db.String(255), default="")  # comma-separated
    metric = db.Column(db.String(200), default="")
    category = db.Column(db.String(120), default="Cybersecurity")
    year = db.Column(db.String(20), default="2026")
    project_type = db.Column(db.String(80), default="Personal Project")
    github_url = db.Column(db.String(255), default="")
    live_url = db.Column(db.String(255), default="")
    order = db.Column(db.Integer, default=0)

    @property
    def tools_list(self):
        if not self.tools:
            return []
        return [t.strip() for t in self.tools.split(",") if t.strip()]

    @property
    def categories_list(self):
        if not self.category:
            return []
        return [c.strip() for c in self.category.split(",") if c.strip()]

    def to_dict(self):
        return {
            "id": self.id,
            "slug": self.slug,
            "title": self.title,
            "description": self.description,
            "tools": self.tools_list,
            "metric": self.metric,
            "category": self.category,
            "categories": self.categories_list,
            "year": self.year,
            "project_type": self.project_type,
            "github_url": self.github_url,
            "live_url": self.live_url
        }


class Certification(db.Model):
    __tablename__ = 'certification'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    issuer = db.Column(db.String(150), nullable=False)
    badge_code = db.Column(db.String(10), default="CERT")
    issue_date = db.Column(db.String(50), nullable=False)
    expiry_date = db.Column(db.String(50), nullable=True)
    cert_id = db.Column(db.String(150), default="")
    verify_url = db.Column(db.String(255), default="#")
    order = db.Column(db.Integer, default=0)

    @property
    def date_string(self):
        if self.expiry_date:
            return f"Issued {self.issue_date} · Expires {self.expiry_date}"
        return f"Issued {self.issue_date}"

    def to_dict(self):
        return {
            "title": self.title,
            "issuer": self.issuer,
            "dates": self.date_string,
            "cert_id": self.cert_id,
            "verify_url": self.verify_url
        }


class Education(db.Model):
    __tablename__ = 'education'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    org = db.Column(db.String(150), nullable=False)
    org_url = db.Column(db.String(255), nullable=True)
    start_date = db.Column(db.String(50), nullable=False)
    end_date = db.Column(db.String(50), nullable=False)
    grade = db.Column(db.String(50), default="")
    gpa = db.Column(db.String(50), default="")
    courses = db.Column(db.Text, default="")
    order = db.Column(db.Integer, default=0)

    @property
    def meta_string(self):
        parts = [f"{self.start_date} — {self.end_date}"]
        meta_sub = []
        if self.gpa:
            meta_sub.append(self.gpa)
        if self.grade:
            meta_sub.append(self.grade)
        if meta_sub:
            parts.append(" · ".join(meta_sub))
        return "<br>".join(parts)

    def to_dict(self):
        return {
            "degree": self.name,
            "institution": self.org,
            "dates": f"{self.start_date} — {self.end_date}",
            "gpa": self.gpa,
            "grade": self.grade,
            "courses": self.courses
        }


class LeadershipActivity(db.Model):
    __tablename__ = 'leadership_activity'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    org = db.Column(db.String(150), nullable=False)
    badge_code = db.Column(db.String(10), default="ACT")
    description = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(200), default="")  # comma-separated; prepend * for highlight
    order = db.Column(db.Integer, default=0)

    @property
    def tags_list(self):
        if not self.tags:
            return []
        items = []
        for t in self.tags.split(","):
            t_clean = t.strip()
            if t_clean:
                is_hl = t_clean.startswith("*")
                items.append({
                    "name": t_clean.lstrip("*"),
                    "highlight": is_hl
                })
        return items

    def to_dict(self):
        return {
            "title": self.title,
            "organization": self.org,
            "description": self.description,
            "tags": [t["name"] for t in self.tags_list]
        }


class ContactInfo(db.Model):
    __tablename__ = 'contact_info'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), default="avinashkumar004004@gmail.com")
    phone = db.Column(db.String(50), default="+91 8437237693")
    location = db.Column(db.String(150), default="Talwara, Punjab, India")
    linkedin_url = db.Column(db.String(255), default="https://www.linkedin.com/in/avinash-kumar-7a394b280/")
    github_url = db.Column(db.String(255), default="https://github.com/Avinashkumar-cloud")

    def to_dict(self):
        return {
            "email": self.email,
            "phone": self.phone,
            "location": self.location,
            "linkedin": self.linkedin_url,
            "github": self.github_url
        }


class Feedback(db.Model):
    __tablename__ = 'feedback'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(100), default="Collaborator")
    company = db.Column(db.String(100), default="")
    rating = db.Column(db.Integer, default=5)
    comment = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.String(50), default="Recent")
    approved = db.Column(db.Boolean, default=True)

    @property
    def author_name(self):
        return self.name

    @property
    def author_role(self):
        return self.role

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "author_name": self.name,
            "role": self.role,
            "author_role": self.role,
            "company": self.company,
            "rating": self.rating,
            "comment": self.comment,
            "date": self.created_at
        }


class ContactMessage(db.Model):
    __tablename__ = 'contact_message'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(150), default="Portfolio Inquiry")
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.String(50), default="Recent")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "subject": self.subject,
            "message": self.message,
            "date": self.created_at
        }

