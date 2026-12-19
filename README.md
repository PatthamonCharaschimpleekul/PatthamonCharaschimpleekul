<div align="center">

<img src="assets/banner.svg" width="100%" alt="Hi, I'm Patthamon — Year-3 AI undergraduate · Harbin Engineering University 🇨🇳" />
<img src="assets/typing-icons.svg" width="100%" alt="Typing toolkit: C++, HTML5, Python, TeX, Jupyter" />

</div>

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 🩺 About me

<table>
<tr>
<td align="center" width="50%">

🎓 **B.Eng. Intelligent Systems Science & Engineering** · *Major: Artificial Intelligence*
*Harbin Engineering University* — College of Intelligent System and Automation · 2024–present

</td>
<td align="center" width="50%">

📚 **B.Sc. Industrial Technology**
*Sukhothai Thammathirat Open University* — Production Engineering Technology & Management · 2024–present

</td>
</tr>
</table>

- 🏥 Open source: **Contributor to [PyHealth](https://github.com/sunlabuiuc/PyHealth)** (UIUC Sun Lab): implemented **II-KEA** (EMNLP 2025), an agentic causal-discovery model for next-visit diagnosis prediction, merged in [#1873](https://github.com/sunlabuiuc/PyHealth/pull/1873)
- 🔬 Research: **physics-informed inversion of ocean-wave dissipation** (PINNs · leak tests for synthetic twins · Hurricane Ian buoys)
- 👑 Intellectual property: <!--ip-summary-->2 petty patents pending & 1 copyright registered<!--/ip-summary--> — details in **Intellectual property** below
- 🗣 ไทย (native) · English (IELTS 5.0) · 中文 (HSK 4) — a Thai AI student living in Harbin 🇨🇳
- 💬 Ask me about RAG evaluation loops, GNNs, or juggling a double degree across two countries

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 👑 Intellectual property

<div align="center">

<img src="assets/ip-banner.svg" width="100%" alt="Three IP milestones: petty patent for PCM cold-chain logistics filed 23 Mar 2026 (pending); petty patent for PALF air filtration filed 21 May 2026 (pending); PALF work copyright registered 7 Sep 2026, No. ว1.001340 — granted" />

</div>

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 💼 Experience

**PyHealth (sunlabuiuc, UIUC)** · *Open-source contributor* — Dec 2026
Merged: [**II-KEA** (EMNLP 2025), PR #1873](https://github.com/sunlabuiuc/PyHealth/pull/1873) · bounty BTY-47

- Re-implemented **II-KEA**: transition-matrix candidates and three LLM agents (knowledge synthesis, causal discovery, decision making) for next-visit ICD-9 prediction on MIMIC-III/IV
- Shipped **40 tests**, API docs and an end-to-end example with an offline fake-LLM mode and a local-only LLM guard for credentialed MIMIC data

**SCG Chemicals (SCGC)** · *Data & AI Intern* — 6 Jul 2026 – 28 Aug 2026
Projects: **Video Knowledge Base** · **AILY Cowork** — enterprise AI-agent desktop app, extended from the open-source **OpenWorker**

- Shipped **8 production AI-agent features** across a full stack: Python backend · React/TypeScript frontend · Rust/Tauri desktop shell
- Built an **LLM-powered Knowledge Graph** (entity/relation extraction → force-directed ECharts) plus a browser knowledge-upload flow grounding the agent in user files
- Designed **Debate Mode** — parallel opposing LLM calls synthesized by an **LLM-as-a-judge**, with keyword scoring + Pydantic filtering for cited, grounded answers
- Engineered **Multi-agent RAG** (LangGraph) with parallel retrieval over text, image OCR & video transcripts (ffmpeg), served as **SSE streaming** on async FastAPI
- Cut serving cost via **multi-model routing (LiteLLM)**; added a Faithfulness/Relevance eval loop with human feedback logged to SQLite
- Ported the app to Windows with full Thai localization; template-driven Office generation (Markdown → PPTX/DOCX/XLSX)

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 🚀 Featured projects

<div align="center">
<table>
<tr>
<td align="center">

<a href="https://github.com/PatthamonCharaschimpleekul/pc-town"><img src="assets/thumb-pc-town.svg" width="420" alt="pc-town — animated preview: a pixel town whose houses double as CPU/RAM meters, windows blinking while a tiny resident walks home"/></a><br/>
🖥️ <b>PC Town</b> · pixel-art system monitor <a href="https://github.com/PatthamonCharaschimpleekul/pc-town"><img src="https://img.shields.io/github/stars/PatthamonCharaschimpleekul/pc-town?style=social" alt="Stars"/></a><br/>
<sub>Python · your machine's load rendered as a living little town</sub>

</td>
<td align="center">

<a href="https://github.com/PatthamonCharaschimpleekul/my-personal-ai-chatbot"><img src="assets/thumb-chatbot.svg" width="420" alt="my-personal-ai-chatbot — animated preview: a question bubble slides in and the agent debate answers with typing dots"/></a><br/>
🤖 <b>My Personal AI Chatbot</b> · local-first multi-agent <a href="https://github.com/PatthamonCharaschimpleekul/my-personal-ai-chatbot"><img src="https://img.shields.io/github/stars/PatthamonCharaschimpleekul/my-personal-ai-chatbot?style=social" alt="Stars"/></a><br/>
<sub>LangGraph debate agents + persona memory · Streamlit · runs fully on Ollama</sub>

</td>
</tr>
<tr>
<td align="center">

<a href="https://github.com/PatthamonCharaschimpleekul/ml-disease-prediction"><img src="assets/thumb-ml-disease.svg" width="420" alt="ml-disease-prediction — animated preview: an ECG trace redraws itself over breathing prediction bars"/></a><br/>
🏆 <b>Top-3</b> coding project · clinical diagnostics via ML <a href="https://github.com/PatthamonCharaschimpleekul/ml-disease-prediction"><img src="https://img.shields.io/github/stars/PatthamonCharaschimpleekul/ml-disease-prediction?style=social" alt="Stars"/></a><br/>
<sub>Random-Forest screening over 130+ symptoms · confidence-scored output · JS symptom UI</sub>

</td>
<td align="center">

<a href="https://github.com/PatthamonCharaschimpleekul/entropy-constrained-spectral-wave-pinn"><img src="assets/thumb-wave-pinn.svg" width="420" alt="Physics-informed wave dissipation — animated preview: a swell crosses the frame until its crest breaks into foam, the dissipation term the network has to reconstruct"/></a><br/>
🔬 <b>Research</b> · physics-informed inversion of ocean-wave dissipation<br/>
<sub>Leak tests for synthetic twins · pre-registered PINN experiments · Hurricane Ian 2022 buoys · paper under review</sub>

</td>
</tr>
</table>
</div>

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 🧰 Tech stack

<div align="center">

<img src="assets/marquee.svg" width="100%" alt="Scrolling parade of tools: Python, C, C++, JavaScript, TypeScript, SQL, React, FastAPI, Streamlit, Pandas, scikit-learn, Tauri" />

</div>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=FFDF6B" alt="Python"/>
  <img src="https://img.shields.io/badge/C-A8B9CC?style=flat&logo=c&logoColor=white" alt="C"/>
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat&logo=c%2B%2B&logoColor=white" alt="C++"/>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=323330" alt="JavaScript"/>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/SQL-4479A1?style=flat&logo=postgresql&logoColor=white" alt="SQL"/>
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white" alt="HTML5"/>
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white" alt="CSS3"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Pandas-E70488?style=flat&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/NumPy-4D77CF?style=flat&logo=numpy&logoColor=white" alt="NumPy"/>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/OpenCV-4129C4?style=flat&logo=opencv&logoColor=white" alt="OpenCV"/>
  <img src="https://img.shields.io/badge/Matplotlib-C0A500?style=flat&logo=matplotlib&logoColor=white" alt="Matplotlib"/>
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat&logo=langchain&logoColor=white" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/LiteLLM-6366F1?style=flat" alt="LiteLLM"/>
  <img src="https://img.shields.io/badge/MCP-7C3AED?style=flat" alt="Model Context Protocol"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=20232A" alt="React"/>
  <img src="https://img.shields.io/badge/Tailwind-06B6D4?style=flat&logo=tailwindcss&logoColor=white" alt="Tailwind CSS"/>
  <img src="https://img.shields.io/badge/Tauri-24C8D7?style=flat&logo=tauri&logoColor=white" alt="Tauri"/>
  <img src="https://img.shields.io/badge/ECharts-AA55FF?style=flat&logo=apacheecharts&logoColor=white" alt="Apache ECharts"/>
  <img src="https://img.shields.io/badge/Vite-646CFF?style=flat&logo=vite&logoColor=white" alt="Vite"/>
  <img src="https://img.shields.io/badge/Pytest-999999?style=flat&logo=pytest&logoColor=white" alt="Pytest"/>
  <img src="https://img.shields.io/badge/Playwright-45BA4B?style=flat&logo=playwright&logoColor=white" alt="Playwright"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white" alt="Git"/>
  <img src="https://img.shields.io/badge/Figma-F24E1E?style=flat&logo=figma&logoColor=white" alt="Figma"/>
</p>
<p align="center"><sub>covers what I actually ship with — from my repos, internship work &amp; resume 🙂</sub></p>

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 📊 Coding stats

<div align="center">

<img src="assets/stats.svg" width="430" alt="GitHub stats card"/>
<img src="assets/top-langs.svg" width="430" alt="Top programming languages"/>

</div>

<div align="center">

<img src="assets/streak.svg" width="480" alt="GitHub streak stats"/>

</div>

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 🐍 My contributions, munched daily

<div align="center">

<img src="assets/snake.gif" width="100%" alt="A dark slate snake eating through my blue-pink contribution grid"/>

</div>

<div align="center">

<img src="assets/divider.svg" width="70%" alt="" />

</div>

## 📫 Let's connect

<p align="center">
  <a href="mailto:patthamon.chr@gmail.com"><img src="https://img.shields.io/badge/Gmail-patthamon.chr-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email me"/></a>
  <a href="https://www.linkedin.com/in/patthamon-charaschimpleekul-3936033b6/"><img src="https://img.shields.io/badge/LinkedIn-Patthamon_C-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
</p>

<p align="center"><img src="https://img.shields.io/badge/STATUS-Open_to_Internship-E58AA8?style=for-the-badge&logo=github&logoColor=white" alt="Open to internship opportunities"/></p>

---

<p align="center"><i>“Bridging code, clinics, and currents.”</i> 🧬🩺🌊</p>
