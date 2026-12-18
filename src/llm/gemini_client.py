import time

from google import genai


class GeminiClient:

    def __init__(
        self,
        api_key
    ):

        self.client = genai.Client(
            api_key=api_key
        )

    def generate(

        self,

        prompt,

        model,

        temperature,

        max_tokens
    ):

        retries = 3

        for attempt in range(
            retries
        ):

            try:

                response = (
                    self.client.models.generate_content(

                        model=model,

                        contents=prompt,

                        config={
                            "temperature":
                                temperature,

                            "max_output_tokens":
                                max_tokens
                        }
                    )
                )

                return response.text

            except Exception as e:

                print(
                    f"Gemini Retry {attempt+1}: {e}"
                )

                time.sleep(2)

        raise RuntimeError(
            "Gemini retries exhausted."
        )