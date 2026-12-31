<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/hero-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/hero-light.svg" alt="Manosakthi, written in dots that rearrange into the Tamil spelling, மனோசக்தி" width="100%"></picture>

### I build AI that reads medical scans, catches fake faces and talks back in Tamil.

I'm Manosakthi Thiyagarajan, an AI engineer from Pollachi, Tamil Nadu, and the founder of [Junglans Solutions](https://www.junglans.in), where we build private AI and web apps for businesses. I studied AI and Data Science (B.Tech, class of 2026, GPA 8.8/10), and I'm open to AI and ML roles.

<p>
<a href="https://manosakthi3112.github.io"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-portfolio-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-portfolio-light.svg" alt="Portfolio" height="44"></picture></a>
<a href="https://github.com/manosakthi3112/manosakthi3112/blob/main/Mano_one_page.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-resume-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-resume-light.svg" alt="Résumé" height="44"></picture></a>
<a href="https://www.linkedin.com/in/manosakthi-thiyagarajan-5141a51b4"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-linkedin-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-linkedin-light.svg" alt="LinkedIn" height="44"></picture></a>
<a href="https://leetcode.com/u/manot6114"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-leetcode-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-leetcode-light.svg" alt="LeetCode" height="44"></picture></a>
<a href="mailto:manot6114@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-email-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/btn-email-light.svg" alt="Email me" height="44"></picture></a>
</p>

## Try something

<a href="https://jungcode.junglans.in"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-jungcode-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-jungcode-light.svg" alt="jungCode running a bubble sort: the current line lights up as the bars swap into order" width="100%"></picture></a>

**[jungCode](https://jungcode.junglans.in)** runs your code one line at a time and shows every variable, the call stack and the complexity as it goes. Paste in Python, JavaScript, C, C++, Java, Go or Rust and press Run. ([source](https://github.com/manosakthi3112/Jung-code))

| Also live in your browser | What you can do there |
|:--|:--|
| [JungVis](https://jungvis.junglans.in) | Watch machine learning models learn |
| [JunglansForge](https://jungforge.junglans.in) | Design a chatbot on a canvas and add it to a website |
| [AR walking directions](https://location-markerless.vercel.app) | Follow a route drawn over your phone's camera view |

Two of my tools are packages you can install:

```sh
pip install jung                # records which code came from AI, and why
npm install @junglans/trail     # site analytics and heatmaps kept in your own database
```

## Selected work

<p>
<a href="https://github.com/manosakthi3112/floor_plan"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-plancraft-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-plancraft-light.svg" alt="PlanCraft3D: upload a floor plan image and get a 3D model you can edit in the browser." width="410"></picture></a>
<a href="https://github.com/manosakthi3112/Emotional"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-aura-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-aura-light.svg" alt="Aura: an emotional companion that answers in English, Tanglish and Tamil." width="410"></picture></a>
<a href="https://github.com/manosakthi3112/RETINOBLASTAMA-DETECTION-USING-DEEP-LEARNING"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-retina-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-retina-light.svg" alt="Retinoblastoma detection: screens retinal images for a childhood eye cancer and shows where the model looked." width="410"></picture></a>
<a href="https://github.com/manosakthi3112/Three-Stage-Face-Anti-Spoofing-"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-spoof-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/work-spoof-light.svg" alt="Three-stage anti-spoofing: tells a live face from a printed photo or a video replayed on a screen." width="410"></picture></a>
</p>

<details>
<summary><b>How PlanCraft3D works</b></summary>
<br>

YOLOv8, OpenCV and Tesseract read the walls, openings and room labels from the uploaded image. FastAPI queues that work through Redis and reports progress over a WebSocket. You correct the 2D plan in Konva, and Three.js builds the 3D model from the same data, ready to export as GLTF or PNG.

The MVP is finished. Undo and redo are the main things still missing. [Read the deep dive](https://github.com/manosakthi3112/floor_plan)

</details>

<details>
<summary><b>How Aura works</b></summary>
<br>

Aura is a fine-tuned BlenderBot 400M with emotion tokens. It detects the language you write in, converts between Tamil script and Tanglish, retrieves related counselling examples from a graph, then scores several candidate replies before it answers. Messages that suggest a crisis skip the model and get a fixed safety response.

[See the code](https://github.com/manosakthi3112/Emotional)

</details>

<details>
<summary><b>How retinoblastoma detection works</b></summary>
<br>

Each retinal image goes through three clean-up steps (MSRCR, CLAHE and vessel suppression) before EfficientNetV2-M classifies it. Grad-CAM then draws a heatmap over the regions that drove the decision, so a clinician can check the reasoning. This is a research project, not a diagnostic device.

[See the code](https://github.com/manosakthi3112/RETINOBLASTAMA-DETECTION-USING-DEEP-LEARNING)

</details>

<details>
<summary><b>How three-stage anti-spoofing works</b></summary>
<br>

1. **Quality check.** Blurred and low-quality frames are rejected first.
2. **Texture and frequency.** EfficientNet looks for skin texture that paper doesn't have, while an FFT branch looks for the moiré pattern a screen leaves behind.
3. **Time.** A live face moves naturally from frame to frame. A photo doesn't.

[See the code](https://github.com/manosakthi3112/Three-Stage-Face-Anti-Spoofing-)

</details>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it does |
|:--|:--|
| [Plant disease detection](https://github.com/manosakthi3112/LEAVE_DISEASE_DETECTION_Multistage) | Sorts leaf photos into 38 healthy and diseased classes with DenseNet201 and EfficientNetV2-M combined |
| [Digital display reader](https://github.com/manosakthi3112/DIGITAL_DISPLAY_DETECTION) | Reads the digits on 7-segment displays with YOLOv8, from images, video or a webcam |
| [Junglans Project Manager](https://github.com/manosakthi3112/JUNGLANS_PROJECT_MANAGER) | Desktop app that catalogues your software projects and keeps the data on your computer |
| [Sign language classifier](https://github.com/manosakthi3112/SIGN-LANGUAGE-CLASSIFICATION-USING-CNN-MODEL-IN-PYTORCH) | Recognises hand signs with a CNN in PyTorch |

These don't have public code yet:

| Project | What it does |
|:--|:--|
| EmoFormer 7B | Emotional language model that tracks mood across a conversation |
| Junglans IDE | Code editor with AI built in that keeps your work private |
| Tamil video pipeline | Generates narrated Tamil videos, 200+ so far |
| MrIntel Ops | Real-time dashboard for monitoring AI infrastructure |
| AI & DS Hub | Learning platform and community for AI and data science |

</details>

## Activity

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/activity-dark.svg"><img src="https://raw.githubusercontent.com/manosakthi3112/manosakthi3112/main/assets/activity-light.svg" alt="A year of GitHub contributions with a snake moving through them, and a count of public repositories by language" width="100%"></picture>

## Awards

| Result | Competition | When |
|:--|:--|:--|
| Top 20 | Convolve 3.0, Pan-IIT AI/ML Hackathon, IIT Guwahati | Dec 2024 |
| Top 16 | Code Fusion 2.0, UIE Chandigarh | Jan 2025 |
| Finalist | YESIST12, IEEE Tunisia Section | Sep 2024 |
| Finalist | Prometeo '25, IIT Jodhpur | Jan 2025 |
| Finalist | Hackfest 2.0, CMR College | Feb 2025 |
| Finalist | H! Hacks 2.0, Anna University | Feb 2025 |
| 1st prize | Paper presentation, KPR Institute of Engineering | Nov 2022 |

## Experience

<details open>
<summary><b>Robotics and AI intern</b>, iHub School of Learning, Coimbatore (Apr to May 2025)</summary>
<br>

- Fed sensor data into robot control systems in Python and simulated movement in ROS
- Built object detection and obstacle avoidance with deep learning

</details>

<details>
<summary><b>Machine learning intern</b>, Live Stream Technologies, Coimbatore (Oct to Nov 2024)</summary>
<br>

- Trained CNN and LSTM models on image and time-series data
- Added NLP text analysis, and improved accuracy through hyperparameter tuning

</details>

<details>
<summary><b>Data science intern</b>, Neha Solutions, Pollachi (Jun to Jul 2024)</summary>
<br>

- Built Python pipelines for cleaning and analysing data, and predictive models on top of them
- Sped up SQL queries and charted results in Matplotlib and Seaborn

</details>

<details>
<summary><b>Skills</b></summary>
<br>

| Area | What I use |
|:--|:--|
| Models | PyTorch, TensorFlow, Transformers, scikit-learn, Ollama |
| Vision | OpenCV, YOLOv8, EfficientNet, Grad-CAM |
| Web | React, Next.js, Three.js, Flask, FastAPI, Node.js |
| Data | PostgreSQL, MongoDB, MySQL, SQLite, Redis |
| Robotics and tools | ROS, Unity, Docker, Git, Linux |
| Languages | Python, JavaScript, TypeScript, Java, C, SQL |

</details>

<details>
<summary><b>Leadership and certifications</b></summary>
<br>

- Secretary, Association of AI and Data Science (Jul 2024 to Apr 2026)
- Additional Secretary, Association of Science and Humanities (Jul 2022 to May 2023)
- Executive member, Association of Computer Science and Engineering, ISTE and EDC (2022 to 2024)

Certificates: Introduction to Data Science and Python Essentials (Cisco), Master MongoDB for Python (GUVI), Master Data Management (TCS iON), SQL and Relational Databases (Cognitive Class), Python Basic (HackerRank).

</details>

## Say hello

Hiring, or have a problem that needs a model? Write to [manot6114@gmail.com](mailto:manot6114@gmail.com).
