from openai import OpenAI
from tools.weather_tool import get_weather_info
from dotenv import load_dotenv
from agent import PromptTemplate
import os, json
from google.genai import types

load_dotenv()
agent = PromptTemplate()
def init_openai_client():
    return OpenAI(
        api_key=os.environ.get("GEMENI_API_KEY"),
        base_url=os.environ.get("GEMINI_BASE_URL")
    )

def get_model_name():
    return os.environ.get("GEMINI_MODEL_NAME")


def generate_response(client, user_input,tools):
    SYSTEM_PROMPT = agent.system_prompt
    while True:
        response = client.chat.completions.create(
            model=get_model_name(),
            messages=[
                {"role":"user","content":f"{user_input}"},
                {"role":"assistant","content":f"{SYSTEM_PROMPT}"}
            ],
            stream=False
        )
        raw_res = response.choices[0].message.content.strip()
        agent.message_history.append({"role":"assistant","contents": f"{raw_res}"})
        print(raw_res, type(raw_res))
        parsed_result = json.loads(raw_res)
        print(agent.message_history)

        if parsed_result.get("step") == "START":
            print(parsed_result.get("contents"))
            continue

        if parsed_result.get("step") == "PLAN":
            print(parsed_result.get("contents"))
            continue

        if parsed_result.get("step") == "OBSERVATION":
            print(parsed_result.get("contents"))
            continue

        if parsed_result.get("step") == "OUTPUT":
            print(parsed_result.get("contents"))
            continue

        if parsed_result.get("step") == "TOOL":
            tool_to_call = parsed_result.get("tool")
            tool_input = parsed_result.get("input")
            print(f"Tool to call {tool_to_call} with {tool_input}")
            tool_resp = tools[tool_to_call](tool_input)
            agent.message_history.append(
                {"role":"developer","contents": f"{json.loads(
                    {
                        "step": "OBSERVE", "tool": "tool_to_call", "input": "tool_input", "output": tool_resp
                        }
                    )}"
                }
            )
            print(tool_resp)
            continue


        
    # chunk = ""
    # for chunk in response:
        
    #     content = chunk.choices[0].delta.content
    #     if content:
    #         print(content, end="", flush=True)
    #         # chunk +=chunk
    # parsed_resul = json.loads(chunk)
    # if parsed_resul.get('step') == "START":
    #     print('')
    agent.message_history.append()


def main():
    client = init_openai_client()
    user_input = input("Enter your question about the weather: ")
    agent.message_history.append(user_input)
    tools = {
        "get_weather":get_weather_info
    }
    generate_response(client, user_input,tools)
    

# print(get_weather_info("Mumbai"))
main()