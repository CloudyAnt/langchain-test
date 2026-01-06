from dotenv import load_dotenv

from agents.common.types import Context
from agents.weather_forecaster.agent import create_qweather_forecaster

load_dotenv()


def main():
    agent = create_qweather_forecaster()

    # `thread_id` is a unique identifier for a given conversation.
    config = {"configurable": {"thread_id": "1"}}
    context = Context(user_id="1", user_role="user")

    # response = agent.invoke(
    #     {"messages": [{"role": "user", "content": "what is the weather outside?"}]},
    #     config=config,
    #     context=context
    # )
    # print(response['structured_response'])

    # ResponseFormat(
    #     punny_response="Florida is still having a 'sun-derful' day! The sunshine is playing 'ray-dio' hits all day long! I'd say it's the perfect weather for some 'solar-bration'! If you were hoping for rain, I'm afraid that idea is all 'washed up' - the forecast remains 'clear-ly' brilliant!",
    #     weather_conditions="It's always sunny in Florida!"
    # )

    for chunk in agent.stream({
        "messages": [{"role": "user", "content": "what is the weather outside?"}]
    }, config=config, context=context, stream_mode="values"):
        # Each chunk contains the full state at that point
        latest_message = chunk["messages"][-1]
        if latest_message.content:
            print(f"Agent: {latest_message.content}")
        elif latest_message.tool_calls:
            print(f"Calling tools: {[tc['name'] for tc in latest_message.tool_calls]}")

    # Note that we can continue the conversation using the same `thread_id`.
    response = agent.invoke(
        {"messages": [{"role": "user", "content": "thank you!"}]},
        config=config,
        context=context
    )

    print(response['structured_response'])
    # ResponseFormat(
    #     punny_response="You're 'thund-erfully' welcome! It's always a 'breeze' to help you stay 'current' with the weather. I'm just 'cloud'-ing around waiting to 'shower' you with more forecasts whenever you need them. Have a 'sun-sational' day in the Florida sunshine!",
    #     weather_conditions=None
    # )


if __name__ == "__main__":
    main()
