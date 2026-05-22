Codes for my Youtube Video [`Microsoft MarkItDown + Hermes Agent: The Ultimate Local Content Engine`](https://youtu.be/xWu_6IFPwtM)

# 🚀 Lazy Creator Content Engine

An autonomous content conversion engine that extracts transcripts from any YouTube video and writes professional, SEO-optimized blog posts, engaging Twitter threads, and LinkedIn carousel scripts in one click.

---

## 📋 Table of Contents
- [Project Description](#project-description)
- [Tech Stack](#tech-stack)
- [Setup Steps (Windows PowerShell)](#setup-steps-windows-powershell)
- [Run Steps](#run-steps)
- [Test Steps](#test-steps)
- [Code Module Explanation](#code-module-explanation)
- [Use Cases](#use-cases)
- [Future Feature Ideas](#future-feature-ideas)

---

## 🔍 Project Description
The **Lazy Creator Content Engine** is designed to streamline multi-platform content generation for creators, marketers, and developers. By taking a YouTube URL, the application uses Microsoft's `markitdown` to fetch and format the transcript, and leverages Nous Research's `hermes_agent` to orchestrate content writing using a local LLM. It produces a rich Markdown file containing a blog post, a 5-part Twitter thread, and a LinkedIn carousel.

---

## 🛠️ Tech Stack
*   **Transcript Extraction:** [Microsoft MarkItDown](https://github.com/microsoft/markitdown)
*   **Agentic Orchestration:** [Nous Research Hermes Agent](https://github.com/NousResearch/Hermes-Agent)
*   **Local Inference:** [Ollama](https://ollama.com) (Running `granite4.1:3b`)
*   **Language:** Python 3.12+

---

## ⚙️ Setup Steps (Windows PowerShell)

Follow these exact steps in your Windows PowerShell terminal to set up the environment and run the application:

1.  **Clone or Navigate to the Workspace:**
    ```powershell
    cd "d:\Ray Codes\AG Projects\Hermes MarkitDown"
    ```

2.  **Create and Activate a Virtual Environment:**
    ```powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    ```

3.  **Install Dependencies:**
    ```powershell
    pip install -r requirements.txt
    ```

4.  **Configure local Ollama Model:**
    Ensure Ollama is running on your local machine, then pull and run the model:
    ```powershell
    ollama pull granite4.1:3b
    ```

---

## 🏃 Run Steps

Execute the script by providing the target YouTube video URL as a command-line argument:

```powershell
python app.py "https://www.youtube.com/watch?v=a_vPhVIPTmU"
```

---

## 🧪 Test Steps

To verify that the setup is fully functional:
1. Run the script with a short YouTube video (e.g. the Rickroll URL shown in the Run Steps).
2. Look for the console outputs showing progress:
   - `🔄 Converting YouTube video to Markdown using MarkItDown...`
   - `✅ Transcript successfully extracted...`
   - `🤖 Preparing content creation prompt for Hermes Agent...`
   - `🔄 Querying local Ollama model (granite4.1:3b)...`
   - `🎉 Success! Generated content saved to: generated_content.md`
3. Open the newly created `generated_content.md` file in your workspace to verify it contains the three clearly separated sections:
   - `### 1) SEO Blog Post`
   - `### 2) 5-Part Twitter Thread`
   - `### 3) LinkedIn Carousel Script`

---

## 📄 Code Module Explanation (`app.py`)

The application logic is contained in `app.py` and is structured as follows:

*   **Argument Verification:** Validates that the user has provided a YouTube URL via command line parameters (`sys.argv`).
*   **Microsoft MarkItDown Engine:** Instantiates `MarkItDown()` and invokes `md.convert(youtube_url)` to fetch captions and convert them to clean text.
*   **Hermes AIAgent Orchestrator:** Instantiates `AIAgent(provider="ollama", model="granite4.1:3b")`.
    *   *Wrapper Design (`hermes_agent.py`):* Extends the default package behavior to set the default local Ollama base URL and dummy credentials, and disable system tools (speeds up execution by removing tool-calling overhead).
*   **Local Inference Pipeline:** Executes the query locally using the `granite4.1:3b` model.
*   **UTF-8 File Output:** Writes the generated response to `generated_content.md` using UTF-8 encoding to avoid Windows encoding errors.

---

## 💡 Use Cases
1.  **Content Repurposing:** Instantly turn long-form video podcasts or webinars into blog posts and social media snippets.
2.  **SEO Strategy Builder:** Create written transcripts and high-quality blog summaries of relevant industry videos to drive search traffic.
3.  **Active Social Presence:** Generate weeks of social media posts (LinkedIn carousels and Twitter threads) from single reference videos.
4.  **Video Study Guides:** Convert educational videos or lectures into structured text summaries and review slides.
5.  **Agency Scaling:** Scale social media copywriting and content pipeline for clients using YouTube video inputs as source material.

---

## 🚀 Future Feature Ideas
1.  **Multilingual Translation:** Automatically translate the transcripts or the output posts into multiple target languages.
2.  **Custom Content Templates:** Provide a CLI switch to choose different writing styles (e.g. Technical, Playful, Persuasive) or layout templates.
3.  **Direct API Publishing:** Integrate with Buffer, Hootsuite, or Twitter/LinkedIn APIs to queue the generated content directly to social queues.
4.  **Local Audio Transcription Fallback:** If YouTube captions are missing, run a local Whisper model to transcribe video audio on the fly.
5.  **Interactive Web UI:** Build a lightweight Streamlit dashboard to paste URLs, edit drafts, and view visual carousel previews.
