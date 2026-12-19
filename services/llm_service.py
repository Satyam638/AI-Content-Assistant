import os
from dotenv import load_dotenv
from groq import Groq, APIError,RateLimitError,APIConnectionError,AsyncGroq
load_dotenv()


# load groq key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found")
# create cleint which send our request to the LLM 
client = AsyncGroq(api_key=api_key)

async def generate_response(prompt,temperature=0.5,max_token=500):
    
    try:
        llm_response = await client.chat.completions.create(
            model="openai/gpt-oss-120b",
                messages=[{
                    "role":"user",
                    "content":prompt
                }],
                temperature=temperature,
                max_tokens=max_token
        )
        return llm_response.choices[0].message.content
    except RateLimitError:
        raise RateLimitError("Groq API Limit Exceeded")
    except APIConnectionError:
        raise APIConnectionError("Unable to connect to Groq API")
    except APIError as error:
        raise RuntimeError(f"Groq API error: {error}")