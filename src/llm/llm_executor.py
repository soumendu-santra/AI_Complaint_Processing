from src.llm.llm_factory import (
    LLMFactory
)


class LLMExecutor:

    def __init__(self, config):

        self.config = config

    def run(

        self,

        provider,

        model,

        temperature,

        max_tokens,

        prompt
    ):

        try:

            print(
                f"Primary Model -> {provider}"
            )

            llm = (
                LLMFactory.get_client(
                    provider
                )
            )

            return llm.generate(

                prompt=prompt,

                model=model,

                temperature=temperature,

                max_tokens=max_tokens
            )

        except Exception as e:

            print(
                f"Primary failed: {e}"
            )

            fallback_cfg = (
                self.config[
                    "fallback"
                ]
            )

            print(
                f"Fallback -> {fallback_cfg['provider']}"
            )

            fallback_llm = (

                LLMFactory.get_client(

                    fallback_cfg[
                        "provider"
                    ]
                )
            )

            return fallback_llm.generate(

                prompt=prompt,

                model=fallback_cfg[
                    "model"
                ],

                temperature=fallback_cfg[
                    "temperature"
                ],

                max_tokens=fallback_cfg[
                    "max_tokens"
                ]
            )