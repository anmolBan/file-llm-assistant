from openai import OpenAI
import json
import os
from dotenv import load_dotenv

from tools.tools import read_file, list_files, write_file, search_in_file

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

TOOLS = {
    "read_file": read_file,
    "list_files": list_files,
    "write_file": write_file,
    "search_in_file": search_in_file
}


def run_llm_assistant(query: str):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": query}],
        tools=[
            {
                "type": "function",
                "function": {
                    "name": "read_file",
                    "description": "Read a file and return content",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "filepath": {"type": "string"}
                        },
                        "required": ["filepath"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_files",
                    "description": "List files in a directory",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "directory": {"type": "string"},
                            "extension": {"type": "string"}
                        },
                        "required": ["directory"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "write_file",
                    "description": "Write content to file",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "filepath": {"type": "string"},
                            "content": {"type": "string"}
                        },
                        "required": ["filepath", "content"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "search_in_file",
                    "description": "Search keyword in file",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "filepath": {"type": "string"},
                            "keyword": {"type": "string"}
                        },
                        "required": ["filepath", "keyword"]
                    }
                }
            }
        ]
    )

    message = response.choices[0].message

    if message.tool_calls:

        for tool_call in message.tool_calls:

            function_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            tool_function = TOOLS[function_name]

            result = tool_function(**args)

            return result

    return message.content