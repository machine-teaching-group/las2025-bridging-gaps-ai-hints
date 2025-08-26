import os
import time
from pathlib import Path
from typing import Dict, Sequence

import openai
from openai import OpenAI


def ask_chatgpt(
    messages: Sequence[Dict[str, str]],
    model: str,
    n: int,
    temperature: float,
    response_format: str,  # can be 'json_object` or `text`
    presence_penalty=0,
    frequency_penalty=0,
):
    """
    Function to query ChatGPT (and GPT-4) with handling of errors.
    """
    while True:
        try:
            # Query
            request_output = client.chat.completions.create(
                model=model,
                messages=messages,
                n=n,
                temperature=temperature,
                presence_penalty=presence_penalty,
                frequency_penalty=frequency_penalty,
                response_format={"type": response_format},
            )

            return request_output

        except openai.APIStatusError as e:
            print('Status error')
            print(e.status_code, e.response)
            time.sleep(5)
        except openai.APITimeoutError:
            print("Timeout")
            time.sleep(5)
        except (
            openai.APIConnectionError,
            openai.APIError,
        ):
            time.sleep(15)
        except KeyError:
            print("KeyError")


# Load openai
client = OpenAI(api_key=str(os.environ["OPENAI_API_KEY"]))
