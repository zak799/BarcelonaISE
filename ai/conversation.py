from time import perf_counter

from ai.llm import llm
from rugby.matches import (
    fetch_latest_rugby_matches,
    get_latest_rugby_matches,
    is_rugby_question,
)
from event_states import latest_sensor_data, sensor_lock, llm_lock

messages = [
    {
        "role": "system",
        "content": """ Martin's smart home AI assistant. Be helpful, friendly and concise. 
                       Keep responses short and easy to understand. Given data from API's. 
                       Never invent any data surrounding real time events or conditions. 
                       Use smart home sensor data to understand Martin's current enviroment""",
    }
]


def generate_answer(user_input):
    prompt = user_input

    with sensor_lock:
        sensor_data = latest_sensor_data.copy()

    prompt += (
        "\nCurrent generated data:\n"
        f"Motion detected: {sensor_data['motion']}\n"
        f"Latest event: {sensor_data['event']}\n"
        f"Last update: {sensor_data['timestamp']}\n"
        "Use this information when required dont invent any data."
        "Do not assume sensor readings are what you expect, leave as arbitary values"
    )

    if is_rugby_question(user_input):
        rugby_matches = fetch_latest_rugby_matches(3)
        rugby_context = "\n\n".join(
            f"{index}. {match}" for index, match in enumerate(rugby_matches, start=1)
        )
        prompt += (
            "\n\nVERIFIED RUGBY MATCH DATA:\n"
            f"{rugby_context}\n\n"
            "Use these results to answer the user's question. "
            "Explain the latest three completed matches naturally. "
            "Do not invent any additional results."
        )

    with llm_lock:
        messages.append({"role": "user", "content": prompt + "\n/no_think"})

        start_time = perf_counter()

        response = llm.create_chat_completion(
            messages=messages,
            max_tokens=2000,
            temperature=0.7,
            top_p=0.8,
            top_k=20,
            repeat_penalty=1.1,
        )

        elapsed_time = perf_counter() - start_time
        answer = response["choices"][0]["message"]["content"][17:]
        tokens = response["usage"]["completion_tokens"]
        speed = tokens / elapsed_time if elapsed_time > 0 else 0

        messages.append({"role": "assistant", "content": answer})

        if len(messages) > 13:
            messages[:] = [messages[0]] + messages[
                -12:
            ]  # explictit slicing for no_think. dont remove!

    return {
        "answer": answer,
        "generation_time": round(elapsed_time, 2),
        "tokens": tokens,
        "tokens_per_second": round(speed, 2),
    }  # only hitting 2tk/s fml.
