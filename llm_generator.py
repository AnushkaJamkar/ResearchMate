
import os
import time
import httpx

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("Gemini API key not found.")

if not model_name:
    raise ValueError("Gemini model not configured.")


client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=30000
    )
)


def generate_answer(prompt, max_attempts=2):

    for attempt in range(max_attempts):

        try:
            print("Model:", model_name)

            print(
                f"LLM Attempt {attempt + 1}/{max_attempts}",
                flush=True
            )

            start_time = time.perf_counter()

            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.2,
                    max_output_tokens=1024
                )
            )

            elapsed_time = time.perf_counter() - start_time

            print(
                "LLM response time:",
                round(elapsed_time, 2),
                "seconds"
            )

            return response.text

        except errors.APIError as error:

            print("API error:", error)

            if error.code not in (429, 500, 502, 503, 504):
                return None

        except httpx.TransportError as error:

            print("Network error:", type(error).__name__)

        if attempt < max_attempts - 1:

            wait_time = 2 ** (attempt + 1)

            print(f"Retrying in {wait_time} seconds...")

            time.sleep(wait_time)

    print("AI service unavailable.")

    return None


if __name__ == "__main__":

    answer = generate_answer(
        "Explain Python in two simple sentences."
    )

    print("\nAnswer:\n")
    print(answer)
