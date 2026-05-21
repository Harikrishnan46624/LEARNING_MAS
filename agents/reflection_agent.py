from langchain_core.prompts import ChatPromptTemplate
from orchestration.llm import llm

prompt = ChatPromptTemplate.from_template("""
You are a response validator.

Check the response for factual or logical errors.

If the response is correct:
RETURN THE RESPONSE ONLY.

If incorrect:
RETURN THE CORRECTED RESPONSE ONLY.

Do not explain anything.

Response:
{response}
""")


def reflection_agent(state):

    print("\n==============================")
    print("REFLECTION AGENT STARTED")
    print("==============================")

    draft = state["draft_response"]

    result = llm.invoke(
        prompt.format(response=draft)
    )

    final = result.content.strip()

    # If model returns validation text accidentally, fallback
    if "RETURN THE RESPONSE" in final:
        final = draft

    print("\nFinal Response:")
    print("----------------------------------")
    print(final)
    print("----------------------------------")

    print("\nREFLECTION AGENT FINISHED")

    return {"final_response": final}