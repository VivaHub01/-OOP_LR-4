from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, DateTime
from datetime import datetime, timezone
from src.order.schemas import OrderPriority, OrderStatus
from src.db.db import Base
from typing import List, Optional
import uuid


class Orders(Base):
    __tablename__ = "orders"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    delivery_address: Mapped[str] = mapped_column(nullable=False)
    amount: Mapped[int] = mapped_column(nullable=False, default=0)
    priority: Mapped[OrderPriority] = mapped_column(nullable=False)
    status: Mapped[OrderStatus] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False)

    costumer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("сustomers.id", ondelete="CASCADE"), nullable=False)
    route_sheet: Mapped[Optional["RouteSheet"]] = relationship("RouteSheet", back_populates="orders")


class Customers(Base):
    __tablename__ = "сustomers"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(nullable=True)
    phone: Mapped[str] = mapped_column(nullable=True)
    delivery_address: Mapped[str] = mapped_column(nullable=False)

    orders: Mapped[List["Orders"]] = relationship("Orders", back_populates="costumer", cascade="all, delete-orphan")