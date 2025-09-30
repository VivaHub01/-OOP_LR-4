from pydantic import BaseModel
from enum import Enum


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"


class RouteSheetStatus(str, Enum):
    DRAFT = "draft"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ON_HOLD = "on_hold"


class ShipmentStatus(str, Enum):
    PENDING = "pending"
    SCHEDULED = "scheduled"
    LOADING = "loading"
    IN_TRANSIT = "in_transit"
    OUT_FOR_DELIVERY = "out_for_delivery"
    DELIVERED = "delivered"
    DELAYED = "delayed"
    CANCELLED = "cancelled"
    RETURNED = "returned"
    PARTIALLY_DELIVERED = "partially_delivered"


class ReceivingStatus(str, Enum):
    EXPECTED = "expected"
    ARRIVED = "arrived"
    UNLOADING = "unloading"
    INSPECTION = "inspection"
    ACCEPTED = "accepted"
    PARTIALLY_ACCEPTED = "partially_accepted"
    REJECTED = "rejected"
    QUARANTINE = "quarantine"
    COMPLETED = "completed"