from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, DateTime
from datetime import datetime, timezone
from src.logistics.schemas import Gender, RouteSheetStatus, ShipmentStatus, ReceivingStatus
from src.db.db import Base
from typing import List, Optional
import uuid


class Receiving(Base):
    __tablename__ = "receiving"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    invoice: Mapped[str] = mapped_column(nullable=False, unique=True)
    status: Mapped[ReceivingStatus] = mapped_column(nullable=False)
    expected_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    received_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    completed_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    supplier_id: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("suppliers.id", ondelete="SET NULL"), nullable=True)


class Warehouse(Base):
    __tablename__ = "warehouses"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(nullable=False)
    address: Mapped[str] = mapped_column(nullable=False, unique=True)

    areas: Mapped[List["WarehouseAreas"]] = relationship("WarehouseAreas", back_populates="warehouse", cascade="all, delete-orphan")


class WarehouseAreas(Base):
    __tablename__ = "warehouse_areas"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(nullable=False)
    min_temp: Mapped[int] = mapped_column(nullable=False)
    max_temp: Mapped[int] = mapped_column(nullable=False)

    warehouse: Mapped["Warehouse"] = relationship("Warehouse", back_populates="areas")
    cells: Mapped[List["Cells"]] = relationship("Cells", back_populates="area", cascade="all, delete-orphan")


class Cells(Base):
    __tablename__ = "cells"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    address: Mapped[str] = mapped_column(nullable=False, unique=True)
    max_height: Mapped[float] = mapped_column(nullable=False)
    max_length: Mapped[float] = mapped_column(nullable=False)
    max_width: Mapped[float] = mapped_column(nullable=False)
    max_depth: Mapped[float] = mapped_column(nullable=False)

    area: Mapped["WarehouseAreas"] = relationship("WarehouseAreas", back_populates="cells")


class Vehicle(Base):
    __tablename__ = "vehicle"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(nullable=False)
    carrying: Mapped[str] = mapped_column(nullable=False)
    capacity: Mapped[str] = mapped_column(nullable=False)

    shipment: Mapped[Optional["Shipments"]] = relationship("Shipments", back_populates="vehicle", uselist=False)


class Drivers(Base):
    __tablename__ = "drivers"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(nullable=False)
    surname: Mapped[str] = mapped_column(nullable=False)
    patronymic: Mapped[str] = mapped_column(nullable=True)
    age: Mapped[int] = mapped_column(nullable=False)
    gender: Mapped[Gender] = mapped_column(nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(nullable=False)

    shipment: Mapped[Optional["Shipments"]] = relationship("Shipments", back_populates="driver", uselist=False)


class Shipments(Base):
    __tablename__ = "shipments"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    route: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[ShipmentStatus] = mapped_column(nullable=False)
    scheduled_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    scheduled_departure: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    scheduled_arrival: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    actual_departure: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    actual_arrival: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False)

    driver: Mapped[Optional["Drivers"]] = relationship("Drivers", back_populates="shipment")
    vehicle: Mapped[Optional["Vehicle"]] = relationship("Vehicle", back_populates="shipment", uselist=False)


class RouteSheet(Base):
    __tablename__ = "route_sheet"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    collector_name: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False)
    status: Mapped[RouteSheetStatus] = mapped_column(nullable=False)
    
    orders: Mapped[List["Orders"]] = relationship("Orders", back_populates="route_sheet",cascade="all, delete-orphan")