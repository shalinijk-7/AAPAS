from agents.weather_agent import weather_agent
from agents.traffic_agent import traffic_agent
from agents.history_agent import history_agent
from agents.reasoning_agent import reasoning_agent
from agents.advisor_agent import advisor_agent
from memory.memory_bank import save_trip

def run_demo(lat, lon, user_id="user1", route_id="routeA"):
    # Step 1: Get data from agents
    weather = weather_agent(lat, lon)
    traffic = traffic_agent(lat, lon)
    history = history_agent(lat, lon)

    # Step 2: Risk scoring + explanation
    reasoning = reasoning_agent(weather, traffic, history)

    numeric_risk = reasoning["numeric_risk"]
    llm_explanation = reasoning["explanation"]

    breakdown = {
        "visibility_m": weather["visibility_m"],
        "congestion": traffic["congestion"],
        "accidents_per_km": history["accidents_per_km"]
    }

    # Step 3: Human-facing advisor
    advisor = advisor_agent(
        user_id=user_id,
        route_id=route_id,
        numeric_risk=numeric_risk,
        llm_explanation=llm_explanation,
        breakdown=breakdown
    )

    # Step 4: Save memory
    save_trip(user_id, route_id, numeric_risk)

    return {
        "weather": weather,
        "traffic": traffic,
        "history": history,
        "reasoning": reasoning,
        "advisor": advisor
    }
