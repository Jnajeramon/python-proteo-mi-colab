from __future__ import annotations

from typing import Dict, Set
from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.domain.models import Agent, AgentStatus, Channel, Interaction, InteractionStatus
from app.domain.routing import assign_interactions

app = FastAPI(title="PYTHON PROTEO MI COLAB")

AGENTS: Dict[str, Agent] = {}
INTERACTIONS: Dict[str, Interaction] = {}


class AgentIn(BaseModel):
    name: str
    skills: Set[str] = Field(default_factory=set)


class InteractionIn(BaseModel):
    channel: Channel
    customer: str
    required_skills: Set[str] = Field(default_factory=set)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/agents")
def create_agent(payload: AgentIn):
    agent_id = str(uuid4())
    agent = Agent(
        id=agent_id,
        name=payload.name,
        skills=set(payload.skills),
        status=AgentStatus.available,
    )
    AGENTS[agent_id] = agent
    return agent


@app.post("/interactions")
def create_interaction(payload: InteractionIn):
    interaction_id = str(uuid4())
    it = Interaction(
        id=interaction_id,
        channel=payload.channel,
        customer=payload.customer,
        required_skills=set(payload.required_skills),
        status=InteractionStatus.queued,
    )
    INTERACTIONS[interaction_id] = it
    return it


@app.post("/routing/run")
def routing_run():
    updated, assignments = assign_interactions(
        agents=list(AGENTS.values()),
        interactions=list(INTERACTIONS.values()),
    )

    for it in updated:
        INTERACTIONS[it.id] = it

    return {"assignments": assignments, "total_interactions": len(updated)}