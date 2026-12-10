"""
Structured, truthful case study metadata for Avinash Kumar's 9 portfolio projects.
Each project uses a distinct layout_variant and clearly distinguishes between
live applications, educational platforms, personal engineering builds, and simulation labs.
"""

CASE_STUDIES = {
    "certiva-visual-labs": {
        "slug": "certiva-visual-labs",
        "layout_variant": "editorial-wide",
        "accent": "#1D4ED8",
        "classification": "Live Educational Platform",
        "role": "Creator & Full-Stack Security Engineer",
        "timeline": "2026",
        "tagline": "Interactive SOC, SIEM, IDS/IPS, and Firewall simulation consoles in the browser.",
        "intro": (
            "Certiva Visual Labs is a containerized web platform built to make enterprise security "
            "operations tangible for learners and junior analysts without requiring heavy local virtual labs."
        ),
        "problem": (
            "Students learning SOC workflows often struggle to install, license, and wire together Wazuh, "
            "Splunk, Suricata, OPNsense, and packet-level attack traffic on modest hardware."
        ),
        "objectives": [
            "Provide interactive, browser-accessible consoles for Wazuh XDR/SIEM, Splunk Enterprise SIEM, Suricata IDS/IPS, and OPNsense Firewall.",
            "Visualize packet flows alongside Nmap and Wireshark inspection workflows in a Cisco Packet Tracer-style canvas.",
            "Simulate repeatable attack scenarios (Brute-Force, SQLi, DDoS, Slowloris, MitM, DNS C2) paired with SOAR response bots."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Web Console Layer", "detail": "Responsive HTML/CSS/JS interactive workbenches for SIEM, IDS, and firewall rule inspection."},
            {"step": "02", "title": "Simulation & SOAR Engine", "detail": "Python backend generating structured security events, alert telemetry, and automated containment flows."},
            {"step": "03", "title": "Dockerized Delivery", "detail": "Single-container Docker deployment configured for Render and Hugging Face Spaces portability."}
        ],
        "implementation": (
            "Built with a Python web server and modular templates, packaged with a Dockerfile and render.yaml "
            "for zero-config cloud deployment. Each lab console models real log formats and rule-matching logic."
        ),
        "challenges_solutions": [
            {"challenge": "Running multiple distinct SOC tool interfaces in a lightweight free-tier container.", "solution": "Unified the lab consoles under a single Python ASGI/WSGI runtime with modular frontend views and deterministic telemetry generators."}
        ],
        "outcomes": [
            "Deployed live on Render with 6+ interactive SIEM, XDR, firewall, and attack-simulation consoles.",
            "Used as an interactive visual practice companion for cybersecurity workflows."
        ],
        "asset_note": "Displayed with a custom system-architecture schematic; live application screenshots can be captured from the deployed Render URL."
    },
    "certiva-practice-terminal": {
        "slug": "certiva-practice-terminal",
        "layout_variant": "system-blueprint",
        "accent": "#0F766E",
        "classification": "Live Microservice",
        "role": "Backend & DevSecOps Engineer",
        "timeline": "2026",
        "tagline": "A 5-in-1 sandboxed CLI microservice for Python, Bash, PowerShell, SQL, and Security Tools.",
        "intro": (
            "Certiva Practice Terminal is an independently deployable FastAPI microservice that powers "
            "browser-based command-line practice across data science, system administration, and security."
        ),
        "problem": (
            "Hands-on technical practice requires switching between Python notebooks, Linux shells, PowerShell, "
            "SQL sandboxes, and security CLIs like nmap or tshark—creating setup friction for learners."
        ),
        "objectives": [
            "Expose a unified, safe execution API for Python (NumPy, Pandas, Scikit-Learn, Matplotlib), Bash, PowerShell, and SQLite.",
            "Support security & networking CLI practice including nmap, tshark, wazuh-logtest, Splunk SPL, Suricata, and Snort.",
            "Package as an isolated Docker/Railway microservice with automated health checks and unit tests."
        ],
        "architecture_steps": [
            {"step": "01", "title": "FastAPI Gateway", "detail": "Routes command payloads by runtime mode and enforces execution guardrails."},
            {"step": "02", "title": "Multi-Runtime Sandboxes", "detail": "Pre-seeded SQLite tables (users, orders, employees, audit_logs), Python data stack, and constrained shell handlers."},
            {"step": "03", "title": "Inline Visual Output", "detail": "Captures Matplotlib/Seaborn plots and structured CLI output for immediate browser rendering."}
        ],
        "implementation": (
            "Implemented in Python with FastAPI/Uvicorn, `course_practices.json` curriculum definitions, "
            "`test_terminal.py` verification suite, and Docker/Railway deployment manifests."
        ),
        "challenges_solutions": [
            {"challenge": "Safely executing user-submitted commands across multiple runtimes in a public cloud container.", "solution": "Scoped shell operations to curated sample logs and read-safe utilities with strict timeout and path constraints."}
        ],
        "outcomes": [
            "Deployed live on Railway serving 5 integrated practice environments from one microservice.",
            "Decoupled from the main LMS so it can scale and deploy independently."
        ],
        "asset_note": "Displayed with an architectural runtime schematic; live terminal UI is accessible via the Railway deployment link."
    },
    "secura-os": {
        "slug": "secura-os",
        "layout_variant": "split-architecture",
        "accent": "#111827",
        "classification": "System Architecture",
        "role": "Creator & Systems Architect",
        "timeline": "2026",
        "tagline": "A Debian 12-based cybersecurity education OS built for scope safety and auditability.",
        "intro": (
            "Secura OS is an open-source Linux distribution project built on Debian 12 (Bookworm) and XFCE 4.18, "
            "designed specifically for cybersecurity practitioners, junior SOC analysts, and authorized lab environments."
        ),
        "problem": (
            "Traditional offensive distributions preload thousands of unvetted tools without scope guardrails, "
            "audit trails, or educational context—leading to accidental misuse and steep learning curves."
        ),
        "objectives": [
            "Curate only verified, high-value defensive, audit, and educational security tools.",
            "Require an active, validated assessment scope before security tools execute.",
            "Record every security operation into a structured, redacted JSONL audit log and isolate labs with rootless Podman."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Debian 12 + XFCE Base", "detail": "Stable Debian Bookworm foundation with Python 3.11+ orchestration."},
            {"step": "02", "title": "Scope & Guardrail Engine", "detail": "Validates target authorization scopes prior to launching assessment utilities."},
            {"step": "03", "title": "JSONL Audit & Podman Labs", "detail": "Structured redacted logging paired with rootless containerized practice labs."}
        ],
        "implementation": (
            "Structured with `src/`, `packaging/`, `docs/`, `tests/`, `SECURITY.md`, and `ACCEPTABLE_USE.md` "
            "under the Apache 2.0 license, currently in its Milestone 1 Foundation phase."
        ),
        "challenges_solutions": [
            {"challenge": "Balancing authentic security tooling with strict safety guardrails for beginners.", "solution": "Wrapped tool invocation with explicit scope validation, risk ratings, and rootless container isolation."}
        ],
        "outcomes": [
            "Established Milestone 1 foundation architecture, documentation, security policy, and Python CLI/test scaffolding on GitHub."
        ],
        "asset_note": "Operating system architecture project; no hosted web URL applies. Repository contains source, docs, and packaging specs."
    },
    "healthlake-payer-etl": {
        "slug": "healthlake-payer-etl",
        "layout_variant": "pipeline-ledger",
        "accent": "#0369A1",
        "classification": "Personal Engineering Project",
        "role": "Data Engineer & Analytics Developer",
        "timeline": "2026",
        "tagline": "Medallion ETL (Bronze → Silver → Gold), STTM, and DuckDB governance for Healthcare Payers.",
        "intro": (
            "HealthLake-Payer-ETL-Governance models real-world Trizetto Facets healthcare payer data workflows "
            "across claims, claim lines, members, providers, and employer groups."
        ),
        "problem": (
            "Healthcare payer analytics teams deal with orphan member/provider keys, duplicate claim lines, "
            "reversals, and EDI 835 CARC denials that silently corrupt downstream reporting without strict DQ gates."
        ),
        "objectives": [
            "Implement a Medallion ETL pipeline (Bronze raw landing, Silver DQ & Quarantine, Gold analytical marts).",
            "Provide an 8-rule Payer Data Quality Scorecard, Data Scenario Analyzer, and Source-to-Target Mapping (STTM).",
            "Deliver an executive Plotly dashboard and multi-table DuckDB SQL Workbench."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Bronze Raw Landing", "detail": "Immutable ingestion of Facets tables with _batch_id, _ingest_ts, and _source_system metadata."},
            {"step": "02", "title": "Silver DQ & Quarantine", "detail": "Deduplication, regex validation (NPI, ICD-10, ISO dates), and routing invalid rows to ERR_CLAIMS / ERR_CLAIM_LINES."},
            {"step": "03", "title": "Gold Marts & DuckDB", "detail": "Analytical marts powering Billed/Allowed/Paid visuals, Sankey lineage, and ad-hoc SQL queries."}
        ],
        "implementation": (
            "Built in Python with Streamlit, DuckDB, Pandas, Plotly, and SQLite, complete with unit tests in `tests/`."
        ),
        "challenges_solutions": [
            {"challenge": "Catching cross-table referential integrity errors before business logic breaks.", "solution": "Built an automated Data Scenario Analyzer detecting reversals (91), denials (11), pended claims (01), COB, and late-arriving dimensions."}
        ],
        "outcomes": [
            "Complete 8-rule DQ scorecard, interactive Sankey lineage, and DuckDB SQL Workbench published on GitHub."
        ],
        "asset_note": "Modeled on synthetic/representative Facets schemas for data engineering demonstration; Render deployment is currently paused."
    },
    "datamind-ai": {
        "slug": "datamind-ai",
        "layout_variant": "product-showcase",
        "accent": "#4F46E5",
        "classification": "Live Application",
        "role": "Full-Stack AI & Data Developer",
        "timeline": "2026",
        "tagline": "Full-stack Streamlit SaaS CSV analyzer with authentication, query history, and Plotly visuals.",
        "intro": (
            "DataMind AI is a full-stack SaaS-style CSV analytics application enabling users to upload datasets, "
            "ask natural-language questions, generate Plotly charts, and revisit saved analysis history."
        ),
        "problem": (
            "Non-technical users and analysts often need quick exploratory statistics and visualizations from CSVs "
            "without writing boilerplate Pandas/Plotly code or paying for external LLM APIs."
        ),
        "objectives": [
            "Build a complete user flow: landing page, secure signup/login authentication, user dashboard, and CSV analyzer.",
            "Support three AI modes: Local (Free built-in engine), Ollama (Free local LLM), and optional OpenAI API with automatic fallback.",
            "Persist per-user query history and dataset exports in SQLite."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Auth & SQLite Persistence", "detail": "Hashed user authentication and per-user analysis history stored in SQLite (`core/auth.py`, `core/db.py`)."},
            {"step": "02", "title": "Hybrid AI Prompt Engine", "detail": "Routes natural-language queries to OpenAI, local Ollama, or the built-in local analytics fallback."},
            {"step": "03", "title": "Interactive Visual Workspace", "detail": "Generates dataset previews, descriptive stats, and exportable Plotly charts (`core/analytics.py`)."}
        ],
        "implementation": (
            "Modular Python/Streamlit codebase separated into `app.py` and `core/` modules (`auth.py`, `db.py`, `analytics.py`), deployed live on Render."
        ),
        "challenges_solutions": [
            {"challenge": "Ensuring the app remains 100% functional when users do not provide an OpenAI API key.", "solution": "Engineered a deterministic local analytics fallback engine plus optional local Ollama integration."}
        ],
        "outcomes": [
            "Live deployed Streamlit application on Render with persistent user accounts and saved query history."
        ],
        "asset_note": "Live application hosted on Render; free-tier instances may take a few seconds to wake on first visit."
    },
    "iso-27001-compliance": {
        "slug": "iso-27001-compliance",
        "layout_variant": "compliance-matrix",
        "accent": "#059669",
        "classification": "Live Application",
        "role": "Security & GRC Developer",
        "timeline": "2026",
        "tagline": "ISMS risk assessment, Annex A control mapping, and audit tracking web platform.",
        "intro": (
            "The ISO 27001 Compliance & Audit Platform digitizes Information Security Management System (ISMS) "
            "workflows, helping organizations and learners map security controls, assess risks, and track audit readiness."
        ),
        "problem": (
            "ISO/IEC 27001 compliance tracking is frequently scattered across static spreadsheets, making control "
            "ownership, gap visibility, and audit preparation error-prone."
        ),
        "objectives": [
            "Provide a structured web interface for ISO/IEC 27001 control mapping and compliance status tracking.",
            "Streamline risk assessment documentation and audit evidence readiness.",
            "Deploy as an accessible cloud web application on Render."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Control & Risk Schema", "detail": "Structured mapping of ISMS domains, controls, risk levels, and remediation status."},
            {"step": "02", "title": "Audit Tracking Workflow", "detail": "Interactive web views for reviewing control coverage and compliance gaps."},
            {"step": "03", "title": "Cloud Deployment", "detail": "Hosted live on Render for immediate browser access."}
        ],
        "implementation": (
            "Built with Python web technologies and GRC domain modeling, deployed live on Render."
        ),
        "challenges_solutions": [
            {"challenge": "Translating dense ISO 27001 clauses into an intuitive operational workflow.", "solution": "Organized controls into clear, filterable assessment views with explicit compliance status indicators."}
        ],
        "outcomes": [
            "Deployed live on Render as an interactive ISMS compliance and audit tracking tool."
        ],
        "asset_note": "Live web application hosted on Render; standalone GitHub repository link can be added when made public."
    },
    "avi-ai-chatbot": {
        "slug": "avi-ai-chatbot",
        "layout_variant": "conversational-flow",
        "accent": "#2563EB",
        "classification": "Personal Project",
        "role": "Python & AI Developer Trainee",
        "timeline": "2025",
        "tagline": "Streamlit & Gemini-powered assistant for data analytics and network configuration automation.",
        "intro": (
            "Built during Python Developer program at TechCadd, AVi is an AI assistant designed to automate "
            "repetitive network configuration queries and perform exploratory data analysis."
        ),
        "problem": (
            "Manual network configuration lookups and repetitive CSV/data summarization slow down junior engineers "
            "and trainees during lab and operations workflows."
        ),
        "objectives": [
            "Integrate Google Gemini API with a responsive Streamlit conversational interface.",
            "Combine NumPy, Pandas, Matplotlib, and Seaborn for inline data analysis and plotting.",
            "Reduce manual configuration drafting time during engineering and lab sessions."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Streamlit UI Layer", "detail": "Custom-styled conversational interface supporting multi-turn prompts."},
            {"step": "02", "title": "Gemini API Reasoning", "detail": "Processes natural-language network automation and data queries."},
            {"step": "03", "title": "Python Analytics Pipeline", "detail": "NumPy/Pandas processing with Matplotlib/Seaborn visual outputs."}
        ],
        "implementation": (
            "Implemented in Python (`AVi_Chatbot.py`) using Streamlit, Google Gemini API, and the Python data science stack."
        ),
        "challenges_solutions": [
            {"challenge": "Keeping responses accurate and actionable for network configuration tasks.", "solution": "Structured prompt templates for network automation queries paired with deterministic Python data processing."}
        ],
        "outcomes": [
            "Handled 50+ queries per session in testing and reduced manual configuration drafting time by ~70% in lab workflows."
        ],
        "asset_note": "Source repository and GitHub Pages site are published; Streamlit runtime requires local execution with a Gemini API key."
    },
    "network-topology-simulation": {
        "slug": "network-topology-simulation",
        "layout_variant": "topology-lab",
        "accent": "#0D9488",
        "classification": "Simulation Lab",
        "role": "Cybersecurity & Network Intern",
        "timeline": "2026",
        "tagline": "10+ Cisco Packet Tracer topologies engineered for firewall hardening and ACL defense.",
        "intro": (
            "A series of simulated enterprise network topologies built in Cisco Packet Tracer to test routing, "
            "VLAN segmentation, Access Control Lists (ACLs), and firewall policies against simulated attacks."
        ),
        "problem": (
            "Misconfigured routing and permissive default firewall rules expose internal subnets to lateral movement "
            "and unauthorized traffic in simulated enterprise networks."
        ),
        "objectives": [
            "Design and simulate 10+ multi-subnet network topologies in Cisco Packet Tracer.",
            "Identify firewall and ACL misconfigurations before hardening.",
            "Validate defense-in-depth rules against simulated attack paths."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Topology Design", "detail": "Multi-router, switch, VLAN, and DMZ segmentation in Cisco Packet Tracer."},
            {"step": "02", "title": "Vulnerability Identification", "detail": "Baseline traffic testing to expose open ports and permissive routing."},
            {"step": "03", "title": "ACL & Firewall Hardening", "detail": "Applied least-privilege ACLs and stateful firewall rules to block unauthorized paths."}
        ],
        "implementation": (
            "Executed across 10+ Cisco Packet Tracer lab scenarios during the Cybersecurity with AI & ML internship at Sortiq Solutions."
        ),
        "challenges_solutions": [
            {"challenge": "Blocking lateral attack paths without breaking legitimate inter-VLAN services.", "solution": "Iteratively tested directional extended ACLs and verified packet flow with simulation mode."}
        ],
        "outcomes": [
            "Reduced simulated attack success rate by 80% across tested Cisco Packet Tracer lab topologies."
        ],
        "asset_note": "Controlled simulation lab environment (Cisco Packet Tracer) — not a live enterprise production network."
    },
    "vulnerability-assessment-lab": {
        "slug": "vulnerability-assessment-lab",
        "layout_variant": "audit-dossier",
        "accent": "#B45309",
        "classification": "Educational & Audit Lab",
        "role": "Cyber Security Analyst",
        "timeline": "2026",
        "tagline": "OWASP Top 10 web security auditing and remediation reporting with OWASP ZAP & Burp Suite.",
        "intro": (
            "Structured Vulnerability Assessment and Penetration Testing (VAPT) workflows using OWASP ZAP, "
            "Burp Suite, and Kali Linux to identify web application weaknesses and document remediations."
        ),
        "problem": (
            "Web applications frequently ship with subtle input validation, session, and header misconfigurations "
            "that require both automated scanning and manual proxy inspection to uncover."
        ),
        "objectives": [
            "Execute baseline and active web scans using OWASP ZAP and Burp Suite in controlled test environments.",
            "Map discovered weaknesses to OWASP Top 10 categories.",
            "Produce clear, reproducible technical VAPT reports with actionable remediation guidance."
        ],
        "architecture_steps": [
            {"step": "01", "title": "Recon & Spidering", "detail": "Mapping endpoints, parameters, and authentication flows via proxy interception."},
            {"step": "02", "title": "Automated & Manual Testing", "detail": "OWASP ZAP active scans paired with Burp Suite Repeater/Intruder verification."},
            {"step": "03", "title": "Remediation Reporting", "detail": "Severity classification, reproduction steps, and concrete developer fixes."}
        ],
        "implementation": (
            "Conducted using Kali Linux, OWASP ZAP, and Burp Suite across authorized web application testing labs."
        ),
        "challenges_solutions": [
            {"challenge": "Filtering false positives from automated scanner output.", "solution": "Manually verified findings in Burp Suite before including them in final remediation reports."}
        ],
        "outcomes": [
            "Standardized technical VAPT reporting templates and hands-on security assessment modules."
        ],
        "asset_note": "Authorized lab and security assessment methodology showcase; specific client/target details are kept confidential."
    }
}


def get_case_study(slug: str):
    return CASE_STUDIES.get(slug)
