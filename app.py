from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from schemas.content_schema import (
    ContentRequest,
    RewriteRequest,
    LinkedInRequest,
    SummaryRequest,
    ExplanationRequest,
)
from controllers.content_controller import(
    generate_content,
    rewrite_content,
    generate_summary,
    explain_topic,
    generate_linkedin_post,
    stream_content
)
app = FastAPI(
    title="AI Content Assistant",
    description="An AI-powered content generation application",
    version="1.0.0"
)
@app.get('/')
def home():
    return {
        "message":"Welcome to Ai-Powered Content Generation Application"
    }

@app.post('/generate')
async def generate_new_content(data:ContentRequest):
    try:
        result = await generate_content(
            data.topic,
            data.keyword,
            data.audience,
            data.style
        )
        return{"success":True,"result":result}
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))


@app.post('/generate/stream')
async def generate_content_stream(data:ContentRequest):
    return StreamingResponse(
        stream_content(data),
        media_type='text/plain'
    )

@app.post('/rewrite/stream')
async def rewrite_again_content(data:RewriteRequest):
    try:
        return StreamingResponse(
            stream_content(data),
            media_type='text/plain'
        )
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))        

@app.post("/summarize/stream")
async def summarizeContent(data: SummaryRequest):

    try:
        return StreamingResponse(
            stream_content(data),
            media_type='text/plain'
        )
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))


@app.post("/explain/stream")
async def explaintopic(data: ExplanationRequest):

    try:
        return StreamingResponse(
            stream_content(data),
            media_type='text/plain'
        )
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))


@app.post("/linkedin")
async def generate_linkedin_content(data: LinkedInRequest):

    try:
        result = await generate_linkedin_post(
            data.topic,
            data.style
        )

        return {"success": True, "result": result}

    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))











