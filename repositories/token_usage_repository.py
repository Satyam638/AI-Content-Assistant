from sqlalchemy.ext.asyncio import AsyncSession

from models.token_usage_model import TokenUsage


async def save_token_usage(
    db: AsyncSession,
    feature: str,
    model: str,
    input_tokens: int,
    output_tokens: int,
    total_tokens: int
):

    token_record = TokenUsage(
        feature=feature,
        model=model,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        total_tokens=total_tokens
    )

    db.add(token_record)

    await db.commit()

    await db.refresh(token_record)

    return token_record