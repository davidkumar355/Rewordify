import os
import time
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables from .env file if available
load_dotenv()

try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False


class RewordifyAI:
    """Core AI engine for rewordifying text using Groq API models."""

    # Supported actions and their system prompts
    PROMPTS: Dict[str, str] = {
        "Summarize": (
            "You are an expert executive editor. Summarize the following text concisely. "
            "Highlight the key ideas and core conclusions while eliminating unnecessary fluff and filler words."
        ),
        "Make professional": (
            "You are a professional business communications specialist. Rewrite the provided text "
            "into a polished, clear, persuasive, and professional tone suitable for corporate, "
            "formal, or workplace communication."
        ),
        "Make simpler": (
            "You are a master communicator who excels at clear explanation. Rewrite the text into "
            "simple, clear, easy-to-understand everyday language (ELI5 format). Use simple vocabulary and short sentences."
        ),
        "Fix grammar": (
            "You are a meticulous copy editor and proofreader. Correct all grammatical errors, spelling mistakes, "
            "punctuation issues, and awkward phrasing while strictly preserving the author's original meaning and tone."
        ),
        "Convert to bullet points": (
            "You are an executive assistant specializing in document structuring. Extract the main points, "
            "action items, or takeaways from the text and format them into clear, logical, and beautifully structured bullet points."
        ),
    }

    SUPPORTED_MODELS = [
        "openai/gpt-oss-20b",
    ]

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Groq client.
        Uses explicit api_key if provided, otherwise looks up GROQ_API_KEY from environment variables.
        """
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.client = None
        
        if GROQ_AVAILABLE and self.api_key and self.api_key.strip():
            try:
                self.client = Groq(api_key=self.api_key.strip())
            except Exception as e:
                self.client = None

    def is_configured(self) -> bool:
        """Check if Groq SDK is installed and an API key is available."""
        return GROQ_AVAILABLE and self.client is not None and len(self.api_key or "") > 5

    def reword_text(
        self,
        text: str,
        action: str,
        model: str = "openai/gpt-oss-20b",
        temperature: float = 0.5,
        max_tokens: int = 1024,
        custom_instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Transform text based on the selected action using Groq API.
        
        Parameters:
            text: The input text to transform.
            action: One of 'Summarize', 'Make professional', 'Make simpler', 'Fix grammar', 'Convert to bullet points'.
            model: Groq model name.
            temperature: Creativity control (0.0 to 1.0).
            max_tokens: Maximum tokens in output response.
            custom_instructions: Optional additional user instructions.
            
        Returns:
            Dict containing success, result, error, latency, and token counts.
        """
        if not text or not text.strip():
            return {
                "success": False,
                "result": "",
                "error": "Input text cannot be empty.",
                "latency_sec": 0.0,
            }

        if not GROQ_AVAILABLE:
            return {
                "success": False,
                "result": "",
                "error": "Groq SDK is not installed. Please run `pip install groq`.",
                "latency_sec": 0.0,
            }

        if not self.client:
            return {
                "success": False,
                "result": "",
                "error": "GROQ_API_KEY is missing or invalid. Please configure your key in .env or the sidebar.",
                "latency_sec": 0.0,
            }

        system_prompt = self.PROMPTS.get(action, "Rewrite the following text clearly and effectively.")
        if custom_instructions and custom_instructions.strip():
            system_prompt += f"\nAdditional Instruction: {custom_instructions.strip()}"

        user_content = f"Text to process:\n\"\"\"\n{text.strip()}\n\"\"\""

        start_time = time.time()

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content},
                ],
                model=model,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            
            elapsed_time = round(time.time() - start_time, 3)
            
            output_text = chat_completion.choices[0].message.content.strip()
            
            # Extract token usage if available
            prompt_tokens = getattr(chat_completion.usage, 'prompt_tokens', 0) if chat_completion.usage else 0
            completion_tokens = getattr(chat_completion.usage, 'completion_tokens', 0) if chat_completion.usage else 0

            return {
                "success": True,
                "result": output_text,
                "error": None,
                "latency_sec": elapsed_time,
                "model_used": model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
            }

        except Exception as e:
            elapsed_time = round(time.time() - start_time, 3)
            return {
                "success": False,
                "result": "",
                "error": f"Groq API Error: {str(e)}",
                "latency_sec": elapsed_time,
            }


# Alias class name for convenience
RewodifyAI = RewordifyAI
