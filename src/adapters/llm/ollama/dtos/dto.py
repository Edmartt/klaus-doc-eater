
def generate_request(llm_model: str, prompt: str, system_prompt: str, think: bool, stream: bool) -> dict:
    return {
            "model": llm_model,
            "prompt": prompt,
            "system": system_prompt,
            "think": think,
            "stream": stream
         }
