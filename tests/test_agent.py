from cathagent.agent import CathAgent


def test_agent_echoes_input():
    agent = CathAgent()
    reply = agent.handle("hello")
    assert "hello" in reply

