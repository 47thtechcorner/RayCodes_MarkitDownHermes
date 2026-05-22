import sys
import os
from markitdown import MarkItDown
from hermes_agent import AIAgent

def main():
    # 1. Input Validation
    if len(sys.argv) < 2:
        print("❌ Error: Missing YouTube URL parameter.")
        print("Usage: python app.py <YOUTUBE_URL>")
        sys.exit(1)
        
    youtube_url = sys.argv[1]
    
    # 2. Extract Transcript using MarkItDown
    print(f"🔄 Converting YouTube video to Markdown using MarkItDown...")
    try:
        md = MarkItDown()
        result = md.convert(youtube_url)
        transcript = result.text_content
        if not transcript or not transcript.strip():
            raise ValueError("The extracted transcript is empty.")
    except Exception as e:
        print(f"❌ MarkItDown failed to extract transcript: {e}")
        sys.exit(1)
        
    print(f"✅ Transcript successfully extracted ({len(transcript)} characters).")
    
    # 3. Formulate Prompt
    print("🤖 Preparing content creation prompt for Hermes Agent...")
    prompt = (
        f"Here is the transcript of the video:\n\n{transcript}\n\n"
        "=========================================\n"
        "INSTRUCTIONS:\n"
        "You are an expert social media manager. Based on the transcript above, you must output 3 things clearly separated by headers:\n"
        "1) An SEO Blog Post\n"
        "2) A 5-part Twitter Thread\n"
        "3) A LinkedIn Carousel script\n\n"
        "Format your output exactly with these headers:\n"
        "### 1) SEO Blog Post\n"
        "### 2) 5-Part Twitter Thread\n"
        "### 3) LinkedIn Carousel Script\n"
    )

    
    # 4. Generate Content with AIAgent (Ollama with Granite 4.1 3b)
    print("🔄 Querying local Ollama model (granite4.1:3b)...")
    try:
        agent = AIAgent(provider="ollama", model="granite4.1:3b")
        response = agent.chat(prompt)
    except Exception as local_err:
        print(f"❌ Local Ollama call failed: {local_err}")
        sys.exit(1)

            
    # 5. Save output to local file
    output_file = "generated_content.md"
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(response)
        print(f"🎉 Success! Generated content saved to: {output_file}")
    except Exception as file_err:
        print(f"❌ Error saving output to file: {file_err}")
        sys.exit(1)

if __name__ == "__main__":
    main()
