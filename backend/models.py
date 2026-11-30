from datetime import datetime
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Frase(Base):

    __tablename__ = "frases"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    texto: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    fecha: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        nullable=False
    )