# cv

## Profile

Tania is a Software Engineer with ten years of operations management experience before entering tech. She completed the Founders and Coders bootcamp and is advancing through 01Founders, a project-based peer-learning software development programme, where she earned Student of the Year and a mentorship position. She works as a Technical Mentor at Capital City College Group, teaching Python, Go, and JavaScript to over 50 students while simultaneously building projects across the stack.

Her approach spans the full development lifecycle — from system design and production code to deployment on Railway, Render, and AWS, and securing applications from the earliest stage. She embeds security from day one, applying Snyk recommendations and DevSecOps practices across front-end components, back-end APIs, and deployment pipelines. She is looking for a development role where she can own real work in a production codebase, contribute meaningfully, and keep growing.

## Technical Skills

Tania writes primarily in Python, Go, TypeScript, and JavaScript, with working knowledge of Rust, C, and Bash. On the front end she builds with React and TypeScript using Vite, integrates REST and GraphQL APIs, works with WebSockets for real-time data, and renders custom data visualisations with SVG.

On the back end she works with FastAPI and Go's standard library, uses PostgreSQL and SQLite for data persistence, and has built authentication systems including OAuth 2.0 and JWT. She containerises applications with Docker and Podman, configures Nginx as a reverse proxy, and deploys to AWS and Google Cloud.

Her DevSecOps toolkit includes Git workflows and GitHub Actions for CI, Snyk CLI for vulnerability scanning, Splunk for log monitoring, and Nmap and Wireshark for network analysis. She is comfortable on Linux (Ubuntu and Debian) and uses grep, awk, sed, and find as daily tools. For project management she holds a Prince2 Foundation certification from the University of Westminster and has worked with Jira, Linear, GitHub Projects, and Trello.

## Security Mindset

Security is not a final step in Tania's workflow — it is present from the earliest design decision. She aligns with Snyk recommendations to identify and mitigate vulnerabilities before they reach production, and in her mentoring work she conducts peer code reviews specifically focused on security vulnerabilities including SQL injection and XSS. She delivers training on secure authentication, principle of least privilege, and secure debugging practices.

This discipline applies across the full stack: front-end input validation, back-end API boundaries, authentication design, and deployment configuration. The passive OSINT CLI she built reflects the same mindset — security tooling designed with an understanding of how it can be misused, and built responsibly. Tania holds a Level 2 Certificate in the Principles of Cyber Security and a Cisco Network Academy badge in Introduction to Cybersecurity, and is completing CS50 from HarvardX.

## Technical Mentoring

Since December 2023 Tania has worked as a Coding Assistant and Technical Mentor at Capital City College Group. She mentors over 50 students through complex coding challenges in Python, Go, and JavaScript, teaches DevOps best practices including Git workflows and command-line proficiency, and conducts code reviews focused on identifying security vulnerabilities and enforcing maintainable style standards.

Earning a mentorship position at 01Founders — after being named Student of the Year — reflects the same pattern: she learns quickly, applies what she learns in production projects, and then teaches it to others. Teaching forces full internalisation of a concept, and it also means she communicates technical decisions clearly, a skill that matters as much in collaborative engineering as in the classroom.

## 01Founders Curriculum Projects

As part of the 01Founders programme, Tania has built and shipped a range of projects that demonstrate full-stack breadth and deliberate engineering choices.

The Gmail MCP Server is a Python-based Model Context Protocol server that lets AI assistants interact with Gmail using OAuth 2.0. It reads unread emails and creates draft replies, demonstrating integration with Google APIs and the MCP standard for AI tooling.

X-PilotLab is a Node.js CLI for controlling drones over UDP. It handles takeoff, landing, movement, and rotation in real-time and includes mission scripting for automated flight patterns — a real-time systems project requiring precise low-level protocol handling.

The Chaikin Algorithm is a Rust implementation of a mathematical curve-smoothing technique, demonstrating that she can pick up systems-level languages and apply non-trivial algorithms outside familiar web patterns.

The Web Forum is a Go application with image uploads and 20MB server-side validation, deployed with Docker. The GraphQL Dashboard is a profile page with JWT authentication that pulls data via GraphQL and renders statistics as custom SVG charts. Groupie Tracker is a Go website that fetches and displays artist and concert data from multiple APIs using custom client-server event handling.

Passive is her Python OSINT command-line tool, built for the 01Founders cybersecurity track: from a full name, IP address, username or phone number it gathers public information, such as directory records in France and the UK, IP geolocation and ISP, and whether the username exists on seven social platforms, using plain HTTP where possible and headless Playwright where a site needs JavaScript. It states clearly that it is for authorised, educational use.

Maze Runner FPS is a multiplayer first-person maze shooter in Rust, played over UDP, built as a two-person team project led by Ibraheem Youssef, who owned the Tokio game server. Tania worked mainly on the client front end: the first-person renderer, input, the HUD with mini-map and FPS counter, and the client networking; she also wrote the project's security audit.

Her public projects are on GitHub at github.com/Pinkish-Warrior.

## Independent Projects

Independently of her coursework, Tania has designed and shipped a set of projects that each reflect a deliberate architectural decision and full ownership from idea to production.

ForgeStack is her DevSecOps playground: the same Flask app built vulnerable and secure, shipped through an insecure pipeline and a secure GitHub Actions pipeline that runs Semgrep, CodeQL, Gitleaks and Trivy in parallel, signs the image with Cosign and verifies the signature before deploy. A real SQL injection exploit leaks data from the vulnerable app and not the secure one, and the gate blocked a pull request (#5) that reintroduced the injection.

GitHandshake is a full-stack TypeScript onboarding platform built as a Turborepo monorepo with a Next.js 14 frontend and NestJS backend, backed by Neon PostgreSQL and built to deploy on Render, with cold-start handling and retry logic. Its 25 automated tests run in GitHub Actions on every pull request.

Lychee App is a full-stack project demonstrating end-to-end delivery.

Lore-IT is a RAG-powered IT support companion for new 1st-line engineers handling Windows and Microsoft 365 tickets, built during Generation UK's IT Support programme. It returns grounded troubleshooting steps with sources, writes copy-paste escalation notes, rewrites technical explanations for end users, and serves 25 scenario walkthroughs; it runs on FastAPI, ChromaDB and the Claude API, with a Next.js frontend, and is live at lore-it.netlify.app.

Her public projects are on GitHub at github.com/Pinkish-Warrior.

## Operational Background

Before entering software development, Tania spent ten years as a Lead Event Architect and Operational Manager in high-end event management and catering in London. This background is not incidental to her engineering career — it is the origin of her systems thinking.

Managing end-to-end operations for hundreds of complex events at venues including Wimbledon, Tottenham Hotspur Stadium, and Westminster Central Hall meant coordinating what she now recognises as front-end, back-end, and vendor systems simultaneously. A critical failure in any layer meant the whole system failed. She learned to design integrated operations with no single point of failure, and to diagnose and resolve problems in real time under pressure.

Every event was a deadline-driven project requiring requirements gathering, rapid prototyping, delivery, and immediate retrospective. She recruited, trained, and led teams of up to 50 staff and managed expectations across all stakeholders from clients to venue owners. This is the foundation of her ability to own a project end to end, communicate technical decisions clearly, and stay composed when production systems need immediate attention.

## Education and Certifications

Tania is advancing through the 01Founders Software Development Programme (2023 – present), a project-based peer-learning programme where she is building systems-level applications and deepening her Rust skills. She completed Generation UK's IT Support programme (2026), a 10-week full-time bootcamp, taught in person in London and developed with Microsoft, covering hardware and software troubleshooting, networks and operating systems with security, and customer communication; during it she built Lore-IT, an IT support companion for 1st-line engineers. She completed the Founders and Coders full-stack JavaScript and TypeScript bootcamp, which focused on collaborative web application development, APIs, testing, and agile delivery. She is 80% through CS50: Introduction to Computer Science from HarvardX.

Her formal education includes a BSBA in Business Management from Universidade Salvador, awarded at 2:1 (Upper Second-Class Honours equivalent, UK). Her certifications include Prince2 Foundation from the University of Westminster, a Level 2 Certificate in the Principles of Cyber Security from NCFE, and a Cisco Network Academy badge in Introduction to Cybersecurity. She speaks English fluently, Portuguese as her native language, and Spanish conversationally.

## Summary

Tania is a Software Engineer who owns the complete product lifecycle — design, build, deployment, and security. She writes in Python, Go, TypeScript, and JavaScript, with working knowledge of Rust and C. She builds with React and FastAPI, containerises with Docker, and deploys to Railway, Render, AWS, and Google Cloud. Security is embedded in her process from day one, not added at the end.

She earned Student of the Year and a mentorship position at 01Founders, and works as a Technical Mentor teaching Python, Go, and JavaScript to over 50 students at Capital City College Group. Her ten-year background in operational management at scale — coordinating complex, high-stakes live events — gives her the systems thinking, deadline discipline, and stakeholder communication that most developers do not have. She is looking for a role where she can contribute to production code, own real problems, and keep learning.
