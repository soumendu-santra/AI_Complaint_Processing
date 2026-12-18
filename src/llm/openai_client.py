from openai import OpenAI


class OpenAIClient:

    def __init__(self, api_key):

        self.client = OpenAI(
            api_key=api_key
        )

    def generate(
        self,
        prompt,
        model,
        temperature,
        max_tokens
    ):
        """
        Generic text generation.
        Used for emails, summaries, etc.
        """

        response = self.client.chat.completions.create(

            model=model,

            temperature=temperature,

            max_tokens=max_tokens,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    def extract_structured(
        self,
        prompt,
        response_model,
        model
    ):
        """
        Structured extraction using Pydantic.
        Returns a validated Pydantic object.
        """

        response = self.client.beta.chat.completions.parse(

            model=model,

            messages=[
                {
                    "role": "system",
                    "content":
                    """
                    Extract information accurately.
                    Return only valid structured data.
                    """
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            response_format=response_model
        )

        return response.choices[0].message.parsed