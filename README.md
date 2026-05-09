---

title: Velra Intelligent Dating
emoji: 💖
colorFrom: pink
colorTo: purple
sdk: docker
app_port: 7860
--------------

# 💖 Velra — AI Relationship Intelligence Engine

Velra is an AI-powered relationship intelligence platform designed for modern dating dynamics.

Unlike generic therapy chatbots, Velra analyzes:

* emotional patterns
* communication consistency
* attraction dynamics
* attachment behavior
* conversational asymmetry
* user intent

to generate psychologically adaptive relationship insights.

Users can upload:

* text conversations
* screenshots
* emotional context

and receive:

* emotional analysis
* strategic guidance
* compatibility insights
* calibrated response suggestions

---

# 🚀 Problem

Modern dating communication is emotionally ambiguous.

People struggle to understand:

* mixed signals
* inconsistent behavior
* attachment imbalance
* emotional availability
* intention mismatch
* casual vs serious dynamics

Existing AI systems provide generic therapy-style advice that ignores the user's actual relationship objective.

---

# ✅ Solution

Velra acts as an emotionally intelligent relationship analysis engine.

The system:

* extracts conversations from screenshots using OCR
* analyzes behavioral patterns using multiple AI agents
* adapts advice based on the user's intent
* generates psychologically calibrated insights

Velra focuses on:

* emotional realism
* strategic adaptability
* modern dating psychology
* objective-aware analysis

---

# 🧠 Core Features

* 💬 Chat + Screenshot Analysis
* 🧠 Multi-Agent Psychological Reasoning
* ⚠️ Contradiction & Risk Detection
* 🎯 Objective-Aware Strategy Generation
* 💘 Suggested Replies & Action Plans
* 🔍 OCR-based Screenshot Understanding
* 🤖 AMD GPU Powered Inference

---

# 🏗️ Architecture

Frontend (Streamlit)
↓
Backend (FastAPI)
↓
OCR Engine (Tesseract)
↓
Multi-Agent Pipeline
↓
Qwen 2.5 7B Inference
↓
AMD MI300X GPU via vLLM

---

# ⚡ AMD Stack Usage

Velra uses:

* AMD MI300X GPUs
* AMD Developer Cloud
* ROCm
* vLLM inference server

The AMD infrastructure enables:

* large-context inference
* multi-agent orchestration
* scalable LLM reasoning
* real-time emotional analysis

AGENTIC AI TRACK :

* Crew AI 
* multi agentic architecure 
* agents are under backend/agents folder.

---

# 📂 Project Structure

```text
frontend/
backend/
Dockerfile
requirements.txt
start.sh
README.md
```

---

# 🌐 Live Demo

Hugging Face Space:

https://huggingface.co/spaces/lablab-ai-amd-developer-hackathon/Velra-Intelligent-Dating

---

# ⚙️ Local Setup

## Create Environment

```bash
python -m venv velra_env
```

Windows:

```bash
velra_env\Scripts\activate
```

Mac/Linux:

```bash
source velra_env/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env`

```env
LLM_PROVIDER=amd
MODEL_NAME=Qwen/Qwen2.5-7B-Instruct
AMD_BASE_URL=http://YOUR_GPU_IP:8000/v1
```

---

## Run Application

```bash
bash start.sh
```

---

# 🎥 Demo

The platform supports:

* screenshot uploads
* OCR extraction
* emotional analysis
* strategy generation
* objective-aware relationship intelligence

---

# 👨‍💻 Built For

AMD x lablab.ai AI Hackathon 2026
