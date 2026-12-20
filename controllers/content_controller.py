from services.llm_service import generate_response,stream_response
from repositories import token_usage_repository
from repositories.token_usage_repository import save_token_usage
from databases.connection import AsyncSessionLocal
from prompts.prompt_templates import (
    CONTENT_GENERATION_PROMPT,
    CONTENT_REWRITE_PROMPT,
    CONTENT_SUMMARY_PROMPT,
    TOPIC_EXPLANATION_PROMPT,
    LINKEDIN_GENERATTION_PROMPT
)

async def generate_content(data):
    prompt = CONTENT_GENERATION_PROMPT.format(
        topic=data.topic,
        keyword=data.keyword,
        style=data.style,
        audience=data.audience
    )

# assign a session to query to the database
    async with AsyncSessionLocal() as db:
        async def handle_usage(usage):
            try:
                await save_token_usage(
                    db=db,
                    feature='content-generation',
                    model="openai/gpt-oss-120b",
                    input_tokens=usage['input_tokens'],
                    output_tokens=usage['output_tokens'],
                    total_tokens=usage['total_tokens']
                )
                print("Token Usage Saved Successfully")
            except Exception as error:
                print(f"Token tracking failed: {error}")

    async for chunk in stream_response(prompt,temperature=0.5,on_usage=handle_usage):
        yield chunk

async def rewrite_content(data):
    prompt = CONTENT_REWRITE_PROMPT.format(
        content=data.content,
        style=data.style,
        keyword=data.keyword
    )
    async with AsyncSessionLocal() as db:
        async def handle_usage(usage):
            try:
                await save_token_usage(
                    db=db,
                    feature='rewrite-content',
                    model="openai/gpt-oss-120b",
                    input_tokens=usage['input_tokens'],
                    output_tokens=usage['output_tokens'],
                    total_tokens=usage['total_tokens']
                )
                print("Token Usage Saved Successfully")
            except Exception as error:
                print(f"Token tracking failed: {error}")

    async for chunk in stream_response(prompt,temperature=0.4,on_usage=handle_usage):
        yield chunk


async def generate_summary(data):
    prompt = CONTENT_SUMMARY_PROMPT.format(
        content=data.content
    )
    async with AsyncSessionLocal() as db:
        async def handle_usage(usage):
            try:
                await save_token_usage(
                    db=db,
                    feature='summary-generation',
                    model="openai/gpt-oss-120b",
                    input_tokens=usage['input_tokens'],
                    output_tokens=usage['output_tokens'],
                    total_tokens=usage['total_tokens']
                )
                print("Token Usage Saved Successfully")
            except Exception as error:
                print(f"Token tracking failed: {error}")
    
    async for chunk in stream_response(prompt,temperature=0.2,on_usage=handle_usage):
        yield chunk

async def explain_topic(data):
    prompt = TOPIC_EXPLANATION_PROMPT.format(
        audience=data.audience,
        topic=data.topic
    )
    async with AsyncSessionLocal() as db:
        async def handle_usage(usage):
            try:
                await save_token_usage(
                    db=db,
                    feature='explain-topic',
                    model="openai/gpt-oss-120b",
                    input_tokens=usage['input_tokens'],
                    output_tokens=usage['output_tokens'],
                    total_tokens=usage['total_tokens']
                )
                print("Token Usage Saved Successfully")
            except Exception as error:
                print(f"Token tracking failed: {error}")
    
    async for chunk in stream_response(prompt, temperature=0.5,on_usage=handle_usage):
        yield chunk

async def generate_linkedin_post(topic,style):
    prompt = LINKEDIN_GENERATTION_PROMPT.format(
        topic=topic,
        style=style
    )
    async with AsyncSessionLocal() as db:
        async def handle_usage(usage):
            try:
                await save_token_usage(
                    db=db,
                    feature='linked-post-generation',
                    model="openai/gpt-oss-120b",
                    input_tokens=usage['input_tokens'],
                    output_tokens=usage['output_tokens'],
                    total_tokens=usage['total_tokens']
                )
                print("Token Usage Saved Successfully")
            except Exception as error:
                print(f"Token tracking failed: {error}")
    
    async for chunk in stream_response(prompt,temperature=0.7,on_usage=handle_usage):
        yield chunk