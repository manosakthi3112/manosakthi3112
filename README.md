<html>
<head>
<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Courier New', monospace;
  background: linear-gradient(135deg, #0a0a0a 0%, #1a0a2e 50%, #0a0a0a 100%);
  color: #06FFA5;
  overflow-x: hidden;
}

.container {
  max-width: 100%;
  margin: 0 auto;
}

/* Header with 3D Animation */
.header {
  background: linear-gradient(90deg, #FF006E, #8338EC, #3A86FF, #06FFA5, #FFBE0B);
  background-size: 300% 300%;
  animation: gradientShift 8s ease infinite;
  padding: 60px 20px;
  text-align: center;
  position: relative;
  overflow: hidden;
}

@keyframes gradientShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120"><path d="M0,50 Q300,0 600,50 T1200,50 L1200,120 L0,120 Z" fill="rgba(255,255,255,0.1)" /><path d="M0,60 Q300,30 600,60 T1200,60 L1200,120 L0,120 Z" fill="rgba(255,255,255,0.05)" /></svg>') repeat-x;
  animation: wave 15s linear infinite;
}

@keyframes wave {
  0% { background-position: 0 0; }
  100% { background-position: 1200px 0; }
}

.header-content {
  position: relative;
  z-index: 2;
  animation: slideDown 1s ease-out;
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

h1 {
  font-size: 4em;
  color: #FFFFFF;
  text-shadow: 0 0 20px #FF006E, 0 0 40px #8338EC;
  margin-bottom: 20px;
  letter-spacing: 3px;
}

.subtitle {
  font-size: 1.8em;
  color: #FFBE0B;
  text-shadow: 0 0 10px #06FFA5;
  margin: 20px 0;
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.8; transform: scale(1.05); }
}

/* Badge Section */
.badges {
  display: flex;
  justify-content: center;
  gap: 15px;
  flex-wrap: wrap;
  margin: 30px 0;
}

.badge {
  background: rgba(255, 255, 255, 0.1);
  border: 2px solid;
  padding: 10px 20px;
  border-radius: 50px;
  font-size: 0.95em;
  font-weight: bold;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
  cursor: pointer;
}

.badge:hover {
  transform: translateY(-5px) scale(1.1);
  box-shadow: 0 10px 30px rgba(255, 0, 110, 0.5);
}

.badge-pink { border-color: #FF006E; color: #FF006E; }
.badge-purple { border-color: #8338EC; color: #8338EC; }
.badge-blue { border-color: #3A86FF; color: #3A86FF; }
.badge-cyan { border-color: #06FFA5; color: #06FFA5; }
.badge-gold { border-color: #FFBE0B; color: #FFBE0B; }

/* Social Links */
.social-links {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin: 30px 0;
  flex-wrap: wrap;
}

.social-btn {
  display: inline-block;
  padding: 12px 25px;
  margin: 0 5px;
  background: linear-gradient(135deg, #FF006E, #8338EC);
  color: white;
  text-decoration: none;
  border-radius: 50px;
  font-weight: bold;
  transition: all 0.3s ease;
  box-shadow: 0 5px 15px rgba(255, 0, 110, 0.3);
  border: none;
  cursor: pointer;
}

.social-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 15px 30px rgba(255, 0, 110, 0.6);
  background: linear-gradient(135deg, #8338EC, #3A86FF);
}

/* Content Section */
.content {
  padding: 60px 40px;
  max-width: 1200px;
  margin: 0 auto;
}

.section {
  margin: 50px 0;
  padding: 30px;
  background: rgba(30, 30, 50, 0.5);
  border-left: 5px solid #06FFA5;
  border-radius: 10px;
  backdrop-filter: blur(5px);
  animation: fadeInLeft 0.8s ease-out;
}

@keyframes fadeInLeft {
  from {
    opacity: 0;
    transform: translateX(-50px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.section h2 {
  font-size: 2em;
  color: #FFBE0B;
  margin-bottom: 20px;
  text-shadow: 0 0 10px #FF006E;
}

.section h3 {
  color: #06FFA5;
  margin: 15px 0 10px 0;
}

/* Skills Grid */
.skills-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin: 20px 0;
}

.skill-card {
  background: linear-gradient(135deg, rgba(255, 0, 110, 0.1), rgba(131, 56, 236, 0.1));
  border: 2px solid #06FFA5;
  padding: 20px;
  border-radius: 10px;
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
}

.skill-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 40px rgba(6, 255, 165, 0.4);
  background: linear-gradient(135deg, rgba(255, 0, 110, 0.2), rgba(131, 56, 236, 0.2));
}

.skill-card h4 {
  color: #FFBE0B;
  margin-bottom: 10px;
}

.skill-bar {
  background: rgba(255, 255, 255, 0.1);
  height: 8px;
  border-radius: 4px;
  overflow: hidden;
  margin: 10px 0;
}

.skill-progress {
  height: 100%;
  background: linear-gradient(90deg, #FF006E, #06FFA5);
  transition: width 1s ease;
  border-radius: 4px;
}

/* Project Cards */
.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 25px;
  margin: 30px 0;
}

.project-card {
  background: linear-gradient(135deg, rgba(58, 134, 255, 0.15), rgba(6, 255, 165, 0.15));
  border: 2px solid #3A86FF;
  border-radius: 15px;
  padding: 25px;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  position: relative;
  overflow: hidden;
}

.project-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s ease;
}

.project-card:hover::before {
  left: 100%;
}

.project-card:hover {
  transform: translateY(-15px) scale(1.02);
  box-shadow: 0 20px 50px rgba(58, 134, 255, 0.5);
  border-color: #06FFA5;
}

.project-title {
  font-size: 1.4em;
  color: #FFBE0B;
  margin-bottom: 10px;
}

.project-status {
  display: inline-block;
  padding: 5px 12px;
  background: linear-gradient(135deg, #FF006E, #8338EC);
  border-radius: 20px;
  font-size: 0.85em;
  margin: 10px 0;
  color: white;
}

.progress-bar {
  background: rgba(255, 255, 255, 0.1);
  height: 6px;
  border-radius: 3px;
  overflow: hidden;
  margin: 15px 0;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #FF006E, #06FFA5);
  border-radius: 3px;
}

/* Stats */
.stats-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 20px;
  margin: 30px 0;
}

.stat-box {
  background: rgba(255, 0, 110, 0.1);
  border: 2px solid #FF006E;
  padding: 25px;
  border-radius: 10px;
  text-align: center;
  transition: all 0.3s ease;
}

.stat-box:hover {
  background: rgba(131, 56, 236, 0.2);
  border-color: #8338EC;
  transform: scale(1.05);
}

.stat-number {
  font-size: 2.5em;
  color: #FFBE0B;
  font-weight: bold;
  text-shadow: 0 0 10px #FF006E;
}

.stat-label {
  color: #06FFA5;
  margin-top: 10px;
  font-size: 0.95em;
}

/* Footer */
.footer {
  background: linear-gradient(90deg, #0a0a0a, #1a0a2e, #0a0a0a);
  padding: 40px;
  text-align: center;
  color: #06FFA5;
  border-top: 3px solid #FF006E;
  margin-top: 60px;
}

.footer h3 {
  color: #FFBE0B;
  margin-bottom: 20px;
  font-size: 1.8em;
}

/* Responsive */
@media (max-width: 768px) {
  h1 { font-size: 2.5em; }
  .subtitle { font-size: 1.2em; }
  .content { padding: 20px; }
  .section { padding: 20px; }
  .skills-grid { grid-template-columns: 1fr; }
  .projects-grid { grid-template-columns: 1fr; }
  .stats-container { grid-template-columns: repeat(2, 1fr); }
}

/* Glassmorphism effect */
.glass {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 10px;
}

/* Hover effects */
.hover-glow:hover {
  box-shadow: 0 0 30px rgba(6, 255, 165, 0.5);
}
</style>
</head>
<body>

<div class="container">
  <!-- HEADER -->
  <div class="header">
    <div class="header-content">
      <h1>🚀 MANOSAKTHI THIYAGARAJAN</h1>
      <div class="subtitle">AI Engineer | ML Researcher | Full-Stack Developer</div>
      
      <div class="badges">
        <div class="badge badge-pink">📍 Pollachi, TN</div>
        <div class="badge badge-purple">🎓 B.E. AI-DS</div>
        <div class="badge badge-blue">📊 GPA 8.8/10</div>
        <div class="badge badge-cyan">🏆 IEEE Finalist</div>
        <div class="badge badge-gold">⚡ Open to Opportunities</div>
      </div>

      <div class="social-links">
        <a href="mailto:manot6114@gmail.com" class="social-btn">📧 Email</a>
        <a href="tel:+919361043465" class="social-btn">📱 Phone</a>
        <a href="https://linkedin.com/in/YOUR-LINKEDIN" class="social-btn">💼 LinkedIn</a>
        <a href="https://github.com/manosakthi3112" class="social-btn">🐙 GitHub</a>
        <a href="https://your-portfolio.com" class="social-btn">🌐 Portfolio</a>
      </div>
    </div>
  </div>

  <!-- MAIN CONTENT -->
  <div class="content">

    <!-- ABOUT SECTION -->
    <div class="section">
      <h2>👨‍💻 About Me</h2>
      <p>Passionate AI Engineer with expertise in building intelligent systems, machine learning models, and innovative solutions. Currently pursuing B.E. in AI & Data Science with a strong focus on Large Language Models, Computer Vision, and Edge AI.</p>
      <div class="stats-container" style="margin-top: 30px;">
        <div class="stat-box">
          <div class="stat-number">8.8</div>
          <div class="stat-label">GPA / 10</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">6+</div>
          <div class="stat-label">Hackathon Wins</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">10+</div>
          <div class="stat-label">Research Papers</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">15+</div>
          <div class="stat-label">Projects</div>
        </div>
      </div>
    </div>

    <!-- SKILLS SECTION -->
    <div class="section">
      <h2>🛠️ Technical Skills</h2>
      <div class="skills-grid">
        <div class="skill-card">
          <h4>🐍 Python</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 95%;"></div>
          </div>
          <small>95% Expert</small>
        </div>
        <div class="skill-card">
          <h4>🤖 Machine Learning</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 92%;"></div>
          </div>
          <small>92% Expert</small>
        </div>
        <div class="skill-card">
          <h4>🔥 PyTorch</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 88%;"></div>
          </div>
          <small>88% Advanced</small>
        </div>
        <div class="skill-card">
          <h4>📊 Data Analysis</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 90%;"></div>
          </div>
          <small>90% Expert</small>
        </div>
        <div class="skill-card">
          <h4>🖼️ Computer Vision</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 88%;"></div>
          </div>
          <small>88% Advanced</small>
        </div>
        <div class="skill-card">
          <h4>💬 NLP & LLMs</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 85%;"></div>
          </div>
          <small>85% Advanced</small>
        </div>
        <div class="skill-card">
          <h4>⚛️ React</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 73%;"></div>
          </div>
          <small>73% Proficient</small>
        </div>
        <div class="skill-card">
          <h4>🤖 ROS & Robotics</h4>
          <div class="skill-bar">
            <div class="skill-progress" style="width: 68%;"></div>
          </div>
          <small>68% Proficient</small>
        </div>
      </div>
    </div>

    <!-- PROJECTS SECTION -->
    <div class="section">
      <h2>🚀 Featured Projects</h2>
      <div class="projects-grid">
        <div class="project-card">
          <div class="project-title">⚡ EmoFormer 7B</div>
          <div class="project-status">65% Complete</div>
          <p>Emotional AI Language Model with multi-turn context tracking and mood-shifting capabilities.</p>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 65%;"></div>
          </div>
          <small>PyTorch • Transformers • CUDA</small>
        </div>
        <div class="project-card">
          <div class="project-title">🗣️ Aura Companion</div>
          <div class="project-status" style="background: linear-gradient(135deg, #06FFA5, #3A86FF);">Live v5.6</div>
          <p>Tamil AI Chatbot with persistent conversation history and personality tuning.</p>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 100%;"></div>
          </div>
          <small>Python • Flask • NLP • MongoDB</small>
        </div>
        <div class="project-card">
          <div class="project-title">🎬 Tamil Video Pipeline</div>
          <div class="project-status" style="background: linear-gradient(135deg, #FFBE0B, #FF006E);">100% Complete</div>
          <p>Automated 200+ video generation pipeline with TTS and rendering.</p>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 100%;"></div>
          </div>
          <small>Python • FFmpeg • TTS • OpenCV</small>
        </div>
        <div class="project-card">
          <div class="project-title">🖥️ Junglans IDE</div>
          <div class="project-status" style="background: linear-gradient(135deg, #8338EC, #06FFA5);">In Progress</div>
          <p>Privacy-first AI development environment with zero external dependencies.</p>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 55%;"></div>
          </div>
          <small>Electron • React • Ollama • SQLite</small>
        </div>
        <div class="project-card">
          <div class="project-title">📱 MrIntel Ops</div>
          <div class="project-status" style="background: linear-gradient(135deg, #3A86FF, #06FFA5);">Live</div>
          <p>Real-time AI infrastructure monitoring and management dashboard.</p>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 100%;"></div>
          </div>
          <small>React • Node.js • WebSocket • Chart.js</small>
        </div>
        <div class="project-card">
          <div class="project-title">🎯 AI & DS Hub</div>
          <div class="project-status" style="background: linear-gradient(135deg, #FF006E, #FFBE0B);">Active</div>
          <p>Educational platform for AI/ML learning and community collaboration.</p>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 78%;"></div>
          </div>
          <small>Django • React • PostgreSQL</small>
        </div>
      </div>
    </div>

    <!-- EXPERIENCE SECTION -->
    <div class="section">
      <h2>💼 Professional Experience</h2>
      <div style="margin: 20px 0;">
        <h3>🤖 Robotics & AI Intern</h3>
        <p><strong>iHub School of Learning, Coimbatore</strong> | Apr – May 2025</p>
        <p>✓ ROS-based robotic control • ✓ PyTorch object detection • ✓ Edge AI optimization</p>
      </div>
      <div style="margin: 20px 0;">
        <h3>🧠 ML Engineer Intern</h3>
        <p><strong>Live Stream Technologies, Coimbatore</strong> | Oct – Nov 2024</p>
        <p>✓ CNN + LSTM pipelines • ✓ NLP with HuggingFace • ✓ Hyperparameter tuning</p>
      </div>
      <div style="margin: 20px 0;">
        <h3>📊 Data Science Intern</h3>
        <p><strong>Neha Solutions, Pollachi</strong> | Jun – Jul 2024</p>
        <p>✓ ETL pipelines • ✓ Dashboard creation • ✓ Predictive modeling</p>
      </div>
    </div>

    <!-- ACHIEVEMENTS SECTION -->
    <div class="section">
      <h2>🏆 Achievements & Recognition</h2>
      <ul style="margin: 20px 0; list-style: none;">
        <li style="margin: 15px 0; padding-left: 30px;">✅ <strong>IEEE YESIST12 Finalist</strong> - Tunisia Section (Sep 2024)</li>
        <li style="margin: 15px 0; padding-left: 30px;">✅ <strong>IIT Guwahati Top 20</strong> - Convolve 3.0 Competition (Dec 2024)</li>
        <li style="margin: 15px 0; padding-left: 30px;">✅ <strong>6 Hackathon Podiums</strong> - National AI/ML Competitions (2023-2025)</li>
        <li style="margin: 15px 0; padding-left: 30px;">✅ <strong>10+ Research Papers</strong> - IEEE & ISTE Publications</li>
        <li style="margin: 15px 0; padding-left: 30px;">✅ <strong>EDC Executive</strong> - Leadership Role (2024-2025)</li>
      </ul>
    </div>

  </div>

  <!-- FOOTER -->
  <div class="footer">
    <h3>Let's Build the Future Together! 🚀</h3>
    <p style="margin: 20px 0; font-size: 1.1em;">
      📧 <a href="mailto:manot6114@gmail.com" style="color: #FFBE0B;">manot6114@gmail.com</a> • 
      📱 <a href="tel:+919361043465" style="color: #FFBE0B;">+91 9361043465</a>
    </p>
    <p style="margin-top: 30px; color: #06FFA5; font-size: 0.95em;">
      Made with ❤️ | Powered by AI | Crafted with Code
    </p>
    <p style="margin-top: 15px; font-size: 0.9em;">
      Last Updated: August 2025 | Status: Open to Opportunities ⚡
    </p>
  </div>

</div>

</body>
</html>