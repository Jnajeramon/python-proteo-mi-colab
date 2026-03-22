from __future__ import annotations

from dataclasses import replace
from typing import Dict, List, Optional, Tuple

from app.domain.models import Agent, AgentStatus, Interaction, InteractionStatus


def _agent_can_take(agent: Agent, interaction: Interaction) -> bool:
    if agent.status != AgentStatus.available:
        return False
    return interaction.required_skills.issubset(agent.skills)


def assign_interactions(
    agents: List[Agent],
    interactions: List[Interaction],
) -> Tuple[List[Interaction], Dict[str, str]]:
    """
    Asigna interacciones queued a agentes available que cumplan skills.
    Regla: un agente solo toma 1 interacción por corrida.
    """
    assignments: Dict[str, str] = {}
    updated: List[Interaction] = []
    busy_agent_ids: set[str] = set()

    for it in interactions:
        if it.status != InteractionStatus.queued:
            updated.append(it)
            continue

        chosen: Optional[Agent] = None
        for a in agents:
            if a.id in busy_agent_ids:
                continue
            if _agent_can_take(a, it):
                chosen = a
                break

        if chosen is None:
            updated.append(it)
            continue

        busy_agent_ids.add(chosen.id)
        assignments[it.id] = chosen.id
        updated.append(
            replace(it, status=InteractionStatus.assigned, assigned_agent_id=chosen.id)
        )

    return updated, assignments