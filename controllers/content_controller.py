from services.llm_service import generate_response,stream_response

from prompts.prompt_templates import (
    CONTENT_GENERATION_PROMPT,
    CONTENT_REWRITE_PROMPT,
    CONTENT_SUMMARY_PROMPT,
    TOPIC_EXPLANATION_PROMPT,
    LINKEDIN_GENERATTION_PROMPT
)

async def generate_content(topic,keyword,audience,style):
    prompt = CONTENT_GENERATION_PROMPT.format(
        topic=topic,
        keyword=keyword,
        audience=audience,
        style=style
    )
    return await generate_response(prompt,temperature=0.3)

async def stream_content(data):
    prompt = CONTENT_GENERATION_PROMPT.format(
        topic = data.topic,
        keyword=data.keyword,
        audience=data.audience,
        style=data.style
    )

    async for chunk in stream_response(prompt,temperature=0.5):
        yield chunk

async def rewrite_content(data):
    prompt = CONTENT_REWRITE_PROMPT.format(
        content=data.content,
        style=data.style
    )
    async for chunk in stream_response(prompt,temperature=0.4):
        yield chunk


async def generate_summary(data):
    prompt = CONTENT_SUMMARY_PROMPT.format(
        content=data.content
    )
    async for chunk in generate_response(prompt,temperature=0.2):
        yield chunk

async def explain_topic(data):
    prompt = TOPIC_EXPLANATION_PROMPT.format(
        audience=data.audience,
        topic=data.topic
    )
    async for chunk in generate_response(prompt, temperature=0.5):
        yield chunk

async def generate_linkedin_post(topic,style):
    prompt = LINKEDIN_GENERATTION_PROMPT.format(
        topic=topic,
        style=style
    )
    return await generate_response(prompt,temperature=0.5)
