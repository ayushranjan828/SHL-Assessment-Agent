from app.agent.planner import decide


def chat(messages):

    action = decide(messages)

    if action == "clarify":

        return {

            "reply": "What role are you hiring for?",

            "recommendations": [],

            "end_of_conversation": False

        }

    if action == "compare":

        return {

            "reply": "I'll compare those assessments using the SHL catalog.",

            "recommendations": [],

            "end_of_conversation": False

        }

    return {

        "reply": "Searching the SHL catalog...",

        "recommendations": [],

        "end_of_conversation": False

    }