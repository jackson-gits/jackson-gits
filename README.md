<img src="./header.svg" width="560" alt="Jackson Raj A | software developer, AI engineer" />

<img src="./about.svg" width="780" alt="about.py: Jackson Raj A, Software Developer / AI Engineer, Chennai, India. B.E. Computer Science Engineering, Saveetha Engineering College. Strengths: secure backend design, full-stack (MERN + TypeScript), AI agent safety testing. Building Creuset, an open-source security gate for AI agents. Open to entry-level software engineering, trainee roles and internships." />

<br>

<a href="https://www.linkedin.com/in/jackson-raj-417321290"><img src="https://img.shields.io/badge/LinkedIn-connect-0A66C2?style=for-the-badge" alt="LinkedIn" /></a>
<a href="mailto:jacksonraj0711@gmail.com"><img src="https://img.shields.io/badge/Email-say_hi-30363d?style=for-the-badge&logo=gmail" alt="Email" /></a>

<br>

### Projects

**Bodilicious**: e-commerce platform, built for a freelance client<br>
Took it from requirements to deployment on its own. It handles the full order lifecycle, including COD, cancellations and returns/refunds. Payments follow a Quote → Init → Verify flow with HMAC-SHA256 signature checks, so prices can't be tampered with. Emails, notifications and Shiprocket logistics syncing run as background jobs on Redis + BullMQ, with retries and exponential backoff.<br>
`React` `TypeScript` `Node.js` `Express` `MongoDB` `Redis` `Razorpay`

<br>

**[Creuset](https://github.com/jackson-gits/Creuset)**: an open-source security gate for AI agents (Apache 2.0) · [Marketplace](https://github.com/marketplace/actions/creuset-agent-security-gate)<br>
Fail-closed by design, with a GitHub Action for CI and a local dashboard to inspect runs. Before an agent ships, it has to pass 26 adversarial tests (prompt injection, tool misuse, jailbreaks, policy and scope violations), scored by deterministic rules plus an LLM judge using median-of-N sampling. Agents run in a locked-down Docker sandbox with a single allowlisted egress proxy. Deploys are blue-green, and a traffic monitor rolls back automatically in about 2.5 seconds when it detects anomalies.<br>
`Python` `FastAPI` `Docker`

<br>

**[ChainWatch](https://github.com/jackson-gits/chainwatch)**: real-time mule-ring detection for UPI-style payments<br>
Links mule-like accounts into rings and recommends allow, verify or hold, with plain-language reasons for a human analyst. Research prototype built for the IBM Z Datathon 2026, tested on synthetic data.<br>
`Python` `FastAPI` `WebSockets` `Docker`

<br>

**Nova**: voice and text desktop AI assistant<br>
Uses LLM tool calling and speech-to-text, with sandboxed file operations and human approval for destructive actions.<br>
`Python` `Groq` `PySide6` `SQLite`

<br>

### Stack

**Languages**
<br>
<img src="https://skillicons.dev/icons?i=java,py,js,ts,cpp,c,dart&theme=dark" alt="languages" />

**Frontend**
<br>
<img src="https://skillicons.dev/icons?i=react,vite,html,css,bootstrap&theme=dark" alt="frontend" />

**Backend & databases**
<br>
<img src="https://skillicons.dev/icons?i=nodejs,express,django,fastapi,mongodb,mysql,redis&theme=dark" alt="backend" />

**Infra & tools**
<br>
<img src="https://skillicons.dev/icons?i=docker,aws,cloudflare,git,github,figma,vscode&theme=dark" alt="tools" />

<br>

### Activity

<img src="./activity.svg" width="780" alt="Radar chart of commits, code reviews, issues and pull requests" />

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jackson-gits/jackson-gits/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/jackson-gits/jackson-gits/output/github-snake.svg" />
  <img alt="contribution graph" src="https://raw.githubusercontent.com/jackson-gits/jackson-gits/output/github-snake.svg" />
</picture>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=jackson-gits&show_icons=true&hide_border=true&bg_color=0D1117&title_color=58A6FF&text_color=C9D1D9&icon_color=58A6FF" />
  <img alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=jackson-gits&show_icons=true&hide_border=true" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=jackson-gits&layout=compact&hide_border=true&bg_color=0D1117&title_color=58A6FF&text_color=C9D1D9" />
  <img alt="Top languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=jackson-gits&layout=compact&hide_border=true" />
</picture>

### Contact

[LinkedIn](https://www.linkedin.com/in/jackson-raj-417321290) · [Email](mailto:jacksonraj0711@gmail.com)
