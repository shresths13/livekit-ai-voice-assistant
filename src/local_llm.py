import json
import time
import urllib.request


class LocalLLM:
    def __init__(self, model="qwen2.5:1.5b"):
        self.model = model
        self.url = "http://127.0.0.1:11434/api/chat"
        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful, concise AI assistant."
            }
        ]

    def chat(self, prompt):
        messages = self.messages + [
            {"role": "user", "content": prompt}
        ]

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        request = urllib.request.Request(
            self.url,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"}
        )

        start = time.perf_counter()

        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.load(response)

        answer = result["message"]["content"]
        latency = time.perf_counter() - start

        self.messages = messages + [
            {"role": "assistant", "content": answer}
        ]

        return answer, latency


if __name__ == "__main__":
    assistant = LocalLLM()

    while True:
        prompt = input("You: ").strip()

        if prompt.lower() in {"exit", "quit"}:
            break

        if not prompt:
            continue

        answer, latency = assistant.chat(prompt)
        print(f"Assistant: {answer}")
        print(f"Latency: {latency:.2f}s")
