from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, DateTime
from datetime import datetime, timezone
from src.inventory.schemas import ProductCategory
from src.db.db import Base
from typing import List, Optional
import uuid


class Products(Base):
    __tablename__ = "products"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(unique=False)
    category: Mapped[ProductCategory] = mapped_column(nullable=False)
    width: Mapped[float] = mapped_column(nullable=False)
    height: Mapped[float] = mapped_column(nullable=False)
    depth: Mapped[float] = mapped_column(nullable=False)
    weight: Mapped[float] = mapped_column(nullable=False)
    exp_date: Mapped[bool] = mapped_column(nullable=False)

    supplier: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("suppliers.id", back_populates="products", ondelete="SET NULL"), nullable=True)
    reserves: Mapped[List["Reserve"]] = relationship("Reserve", back_populates="product", cascade="all, delete-orphan")


class Suppliers(Base):
    __tablename__ = "suppliers"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(unique=False)
    email: Mapped[str] = mapped_column(nullable=False)
    phone: Mapped[str] = mapped_column(nullable=False)
    address: Mapped[str] = mapped_column(nullable=False)

    products: Mapped[list["Products"]] = relationship("Products", back_populates="supplier", cascade="all, delete-orphan")
    receivings: Mapped[List["Receiving"]] = relationship("Receiving", back_populates="supplier", cascade="all, delete-orphan")


class Reserve(Base):
    __tablename__ = "reserve"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    amount: Mapped[int] = mapped_column(nullable=False, default=0)
    batch_number: Mapped[int] = mapped_column(nullable=False)
    product_date: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    exp_date: Mapped[datetime] = mapped_column(DateTime, nullable=True)

    product: Mapped["Products"] = relationship("Products", back_populates="reserves")