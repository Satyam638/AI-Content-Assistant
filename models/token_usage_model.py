from sqlalchemy import Integer, String, DateTime, func
from datetime import datetime
from databases.connection import Base
from sqlalchemy.orm import Mapped, mapped_column

class TokenUsage(Base):
    __tablename__ = 'token_usage'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    feature:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    model:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    input_tokens:Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    output_tokens: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    total_tokens: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    created_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )