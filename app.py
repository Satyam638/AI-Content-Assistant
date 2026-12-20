from contextlib import asynccontextmanager
from sqlalchemy import text
from databases.connection import engine, get_db
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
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
)

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Application startup
    try:
        # lets connect with the database
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))

        print("PostgreSQL connected successfully!")

    except Exception as error:
        print(f"Database connection failed: {error}")
        raise

    yield

    # Application shutdown
    await engine.dispose()
    print("Database connection pool closed.")


app = FastAPI(lifespan=lifespan)
# --------------------------ENDPOINTS START-------------------------------------------
@app.get('/')
def home():
    return {
        "message":"Welcome to Ai-Powered Content Generation Application"
    }

@app.post('/generate')
async def generate_new_content(data:ContentRequest,db:AsyncSession= Depends(get_db)):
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
        generate_content(data),
        media_type='text/plain'
    )

@app.post('/rewrite/stream')
async def rewrite_again_content(data:RewriteRequest):
    try:
        return StreamingResponse(
            rewrite_content(data),
            media_type='text/plain'
        )
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))        

@app.post("/summarize/stream")
async def summarizeContent(data: SummaryRequest):

    try:
        return StreamingResponse(
            generate_summary(data),
            media_type='text/plain'
        )
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error))


@app.post("/explain/stream")
async def explaintopic(data: ExplanationRequest):

    try:
        return StreamingResponse(
            explain_topic(data),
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











