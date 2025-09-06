# 🏷️ AI Coding Agent

GitHub Repository: [RajdeepKushwaha5/AI-Agent](https://github.com/RajdeepKushwaha5/AI-Agent)

A secure, extensible AI-powered coding assistant designed to automate developer tasks, debug code, and manage files within a controlled environment. The agent leverages Google Gemini for natural language understanding and tool orchestration, enabling safe and productive codebase interaction.


## 🚀 Deployment Status
---

- Custom tool functions (file management, code execution)
---

## 📦 Features
- List files and directories with metadata
- Read file contents securely
- Write and update files with guardrails
- Run Python scripts with controlled arguments
- Automated bug fixing and code refactoring
- Multi-step reasoning and conversation
- Error handling and audit logging

---

## 🧑‍💻 Installation Instructions
1. Clone the repository:
   ```sh
   git clone https://github.com/RajdeepKushwaha5/AI-Agent.git
   cd AI-Agent/aiagent
   ```
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Set up your `.env` file with your Gemini API key:
   ```env
   GEMINI_API_KEY=your-key-here
   ```
4. Run the agent:
   ```sh
   uv run main.py "your prompt here"
   ```

---

## ⚙️ Usage Guide
- Interact with the agent using natural language prompts (e.g., "fix the bug: 3 + 7 * 2 shouldn't be 20").
- Manage files: create, read, update, and list files and directories.
- Run Python scripts and view their output.
- The agent will automatically plan and execute the necessary tool calls to fulfill your request.

---

## 🐞 Known Issues or Limitations
- All file operations are strictly limited to the working directory for security.
- Only Python scripts are supported for code execution.
- No network access or external API calls beyond Gemini.
- Multi-file and cross-module reasoning is limited by LLM context size.

---

## 📁 Folder Structure Overview
```
aiagent/
├── main.py
├── call_function.py
├── functions/
│   ├── get_files_info.py
│   ├── get_files_content.py
│   ├── run_python_file.py
│   └── write_file.py
├── calculator/
│   ├── main.py
│   ├── pkg/
│   │   ├── calculator.py
│   │   └── render.py
│   ├── tests.py
│   └── README.md
├── .env
```

---

## 📬 Contact & Contribution
- For questions or contributions, please open an issue or pull request on GitHub.
- Maintainer: Rajdeep Kushwaha ([rajdeepsingh10789@gmail.com](mailto:rajdeepsingh10789@gmail.com))

---

