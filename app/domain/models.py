from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional, Set


class Channel(str, Enum):
    voice = "voice"
    outbound = "outbound"
    whatsapp = "whatsapp"
    email = "email"


class AgentStatus(str, Enum):
    available = "available"
    busy = "busy"
    offline = "offline"


class InteractionStatus(str, Enum):
    queued = "queued"
    assigned = "assigned"
    done = "done"
    abandoned = "abandoned"


@dataclass(frozen=True)
class Agent:
    id: str
    name: str
    skills: Set[str] = field(default_factory=set)
    status: AgentStatus = AgentStatus.available


@dataclass(frozen=True)
class Queue:
    id: str
    name: str
    channel: Channel
    required_skills: Set[str] = field(default_factory=set)


@dataclass(frozen=True)
class Interaction:
    id: str
    queue_id: str
    channel: Channel
    customer: str
    required_skills: Set[str] = field(default_factory=set)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    status: InteractionStatus = InteractionStatus.queued
    assigned_agent_id: Optional[str] = None

