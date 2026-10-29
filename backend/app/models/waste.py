"""Waste management models: bins, collections and routes."""
from __future__ import annotations

import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import Boolean, DateTime, Enum, Float, ForeignKey, Index, Integer, JSON, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class WasteBin(Base):
    __tablename__ = "waste_bins"
    __table_args__ = (Index("ix_waste_bins_fill_level", "fill_level_percent"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    bin_code: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    bin_type: Mapped[str] = mapped_column(String(50), default="general")
    address: Mapped[str] = mapped_column(String(500), nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    capacity_liters: Mapped[float] = mapped_column(Float, nullable=False, default=240.0)
    fill_level_percent: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    last_emptied: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    last_reading: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    requires_collection: Mapped[bool] = mapped_column(Boolean, default=False)
    ward: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    zone: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    collections: Mapped[List["WasteCollection"]] = relationship("WasteCollection", back_populates="bin")


class WasteCollection(Base):
    __tablename__ = "waste_collections"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    bin_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("waste_bins.id"), nullable=False)
    collected_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    fill_level_before: Mapped[float] = mapped_column(Float, nullable=False)
    collected_liters: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    collector_id: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    bin: Mapped["WasteBin"] = relationship("WasteBin", back_populates="collections")
    collector: Mapped[Optional["User"]] = relationship("User")


class CollectionRoute(Base):
    __tablename__ = "collection_routes"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    route_name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    zone: Mapped[str] = mapped_column(String(100), nullable=False)
    scheduled_day: Mapped[str] = mapped_column(String(20), nullable=False)
    scheduled_time: Mapped[str] = mapped_column(String(10), nullable=False)
    bin_sequence: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    assigned_vehicle: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    assigned_crew: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
