from app.domain.models import Agent, AgentStatus, Channel, Interaction, InteractionStatus
from app.domain.routing import assign_interactions

def test_assign_interaction_requires_skill():
    agents = [
        Agent(id="a1", name="Ana", skills={"ventas"}, status=AgentStatus.available),
        Agent(id="a2", name="Luis", skills={"soporte"}, status=AgentStatus.available),
    ]

    interactions = [
        Interaction(
            id="i1",
            channel=Channel.voice,
            customer="+5215550000000",
            required_skills={"soporte"},
            status=InteractionStatus.queued,
        )
    ]

    updated, assignments = assign_interactions(agents=agents, interactions=interactions)

    assert assignments == {"i1": "a2"}
    assert updated[0].status == InteractionStatus.assigned
    assert updated[0].assigned_agent_id == "a2"