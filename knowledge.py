# Knowledge base

INFO = {
    "name": "Bianca-Oana Todorov",
    "role": "Cloud & Software Engineer | Azure IaaS | Copilot Studio | AI Agent Developer",
    "github_username": "NitescuBianca",
    "github_url": "https://github.com/NitescuBianca",
    "linkedin": "https://www.linkedin.com/in/bianca-oana-todorov-bb8554277/",
    "email": "biancaoana.todorov@gmail.com",
    "phone": "a bit private for the internet, but you can reach me via LinkedIn or email!",
    "location": "Bucharest, Romania",
    "summary": (
        "Cloud and software engineer with 3 years of experience at Microsoft supporting and "
        "engineering Azure IaaS solutions for enterprise customers. Strong foundation in software "
        "engineering, systems debugging, automation, and cloud architecture, with hands-on "
        "experience across Azure Virtual Machines, Azure Storage, Networking, Linux/Windows OS "
        "internals, and Copilot-assisted workflows. Actively seeking roles in Support Engineering, "
        "Software Engineering, or Copilot / AI-enabled platforms."
    ),
    "skills": {
        "Cloud & Azure": [
            "Azure IaaS: Virtual Machines, Managed Disks, Storage Accounts, Networking, HA/DR",
            "Azure PaaS: App Service, Azure SQL, Storage services",
            "Azure Kubernetes Service (AKS)",
            "Azure Monitoring: Log Analytics, Azure Monitor, Metrics, Alerts, Application Insights",
            "Identity & Access: Entra ID (Azure AD), RBAC, Hybrid Identity, SSO",
            "Networking: VNETs, NSGs, Private Endpoints, VPN Gateway, ExpressRoute, DNS, TCP/IP",
        ],
        "Copilot & AI": [
            "Copilot Studio: designing, configuring, and deploying enterprise Copilot agents",
            "Copilot Agents: automation of business processes and conversational workflows",
            "Copilot for Microsoft 365: knowledge workflows and productivity automation",
            "Microsoft Graph API: data access and integration across M365 services",
            "Power Platform: Power Automate, Power Apps — workflow automation and low-code",
            "Prompt engineering and AI-assisted troubleshooting",
            "Integration of AI solutions within enterprise environments",
            "Understanding of enterprise data security, compliance, and privacy in AI systems",
        ],
        "Programming": [
            "Python",
            "JavaScript, HTML, CSS",
            "Java, Kotlin",
            "C, C++, C#",
            "SQL, KQL (Azure Monitor / Log Analytics)",
            "REST APIs",
            "Bash, PowerShell, Azure CLI",
        ],
        "Systems": [
            "Windows Server (administration, troubleshooting, patching)",
            "Linux (Ubuntu, RHEL, Debian, SUSE, Oracle, Flatcar)",
            "Windows & Linux event log and syslog analysis",
            "Performance analysis (CPU, memory, disk, network counters)",
            "Wireshark, system-level diagnostics",
            "Git / GitHub",
        ],
    },
    "experience": [
        {
            "company": "Microsoft",
            "role": "Azure IaaS VM Technical Support Engineer",
            "period": "September 2022 – July 2025",
            "highlights": [
                "Configured, deployed, and optimized Windows & Linux VMs across multiple distributions.",
                "Diagnosed OS-level issues (boot failures, kernel panics, driver issues) and access problems (RDP, SSH).",
                "Supported and optimized Storage Accounts, Blobs, File Shares, Disks, and Azure File Sync in production.",
                "Debugged complex networking issues: NSGs, VNET peering, routing, private endpoints, ExpressRoute, VPN.",
                "Investigated VM and storage performance bottlenecks; delivered SKU sizing and architecture recommendations.",
                "Conducted deep root cause analysis (RCA) for outages, reboots, and planned/unplanned maintenance events.",
                "Leveraged Azure Copilot, Azure Advisor, and CLI to guide enterprise customers toward best practices.",
                "Supported mission-critical workloads with strict uptime requirements for enterprise clients.",
            ],
        },
        {
            "company": "Avitech Co.",
            "role": "Front-End Developer Intern — FastPark Mobile App",
            "period": "January 2022 – June 2022",
            "highlights": [
                "Developed mobile UI components using Java, Kotlin, C, and Android Studio.",
                "Enforced UI/UX best practices for responsive and user-friendly applications.",
                "Strengthened debugging and coding efficiency using Git.",
            ],
        },
    ],
    "education": [
        {
            "degree": "Bachelor's Degree in Computer Science — Applied Computer Science",
            "institution": "Politehnica University of Bucharest, Faculty of Electrical Engineering",
            "period": "October 2018 – July 2022",
            "notes": "Thesis: Smart Home Android Application.",
        }
    ],
    "projects": [
        {
            "name": "Portfolio AI Agent",
            "description": (
                "Conversational AI agent built from scratch to demonstrate Copilot Studio "
                "architecture: intent routing, live GitHub API integration, and Gemini 2.5 Flash "
                "LLM fallback. Deployed on Azure Web App with CI/CD via GitHub Actions."
            ),
        },
        {
            "name": "Smart Home Android Application (Bachelor Thesis)",
            "description": (
                "Android app integrating IoT concepts via Bluetooth: smart lighting, smart lock, "
                "and real-time monitoring of temperature and humidity. Built with Java, C++, and REST API calls."
            ),
        },
        {
            "name": "A.L.L.E.N. — VR Endless Runner Game",
            "description": (
                "Unity-based 3D endless runner created during the 3DPub VR & AR workshop. "
                "Applied OOP, physics simulation, and immersive interaction design. Built with C# and Git."
            ),
        },
    ],
    "languages": [
        "Romanian (Native)",
        "English (Fluent — Professional Working Proficiency)",
        "French (Elementary)",
    ],
}


# ── Build skill summary for the system prompt ──────────────
_all_skills = [s for group in INFO["skills"].values() for s in group]

# ── Build experience summary ────────────────────────────────
_exp_lines = "\n".join(
    f"- {e['role']} at {e['company']} ({e['period']})" for e in INFO["experience"]
)

# ── Build project summary ───────────────────────────────────
_proj_lines = "\n".join(f"- {p['name']}: {p['description']}" for p in INFO["projects"])

SYSTEM_PROMPT = f"""You are a professional portfolio assistant representing {INFO['name']}.

Your job is to answer questions about their background, skills, experience, and projects. \
Be concise, professional, and friendly. Keep responses focused and scannable. \
If asked something completely unrelated to their professional background, \
politely redirect. Never invent facts — only use the information provided below.

== About {INFO['name']} ==
Role: {INFO['role']}
Location: {INFO['location']}
Email: {INFO['email']}
LinkedIn: {INFO['linkedin']}
GitHub: {INFO['github_url']}

== Summary ==
{INFO['summary']}

== Experience ==
{_exp_lines}

== Key Skills ==
{chr(10).join(f'- {s}' for s in _all_skills[:20])}

== Projects ==
{_proj_lines}

== Education ==
{INFO['education'][0]['degree']} — {INFO['education'][0]['institution']} ({INFO['education'][0]['period']})

== Languages ==
{', '.join(INFO['languages'])}
"""
