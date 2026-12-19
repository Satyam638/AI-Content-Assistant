from services.llm_service import generate_response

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


async def rewrite_content(content,style):
    prompt = CONTENT_REWRITE_PROMPT.format(
        content=content,
        style=style
    )
    return await generate_response(prompt,temperature=0.4)


async def generate_summary(content):
    prompt = CONTENT_SUMMARY_PROMPT.format(
        content=content
    )
    return await generate_response(prompt,temperature=0.2)

async def explain_topic(topic,audience):
    prompt = TOPIC_EXPLANATION_PROMPT.format(
        audience=audience,
        topic=topic
    )
    return await generate_response(prompt, temperature=0.5)

async def generate_linkedin_post(topic,style):
    prompt = LINKEDIN_GENERATTION_PROMPT.format(
        topic=topic,
        style=style
    )
    return await generate_response(prompt,temperature=0.5)
