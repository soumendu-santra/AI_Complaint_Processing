from src.llm.llm_executor import (
    LLMExecutor
)


class EmailGenerator:

    def __init__(self, config):

        self.config = config

        self.executor = LLMExecutor(
            config
        )

    def generate(
        self,
        case_data
    ):

        task_cfg = (
            self.config["tasks"]
            ["email_generation"]
        )

        prompt = f"""
Generate a professional customer email.

Customer:
{case_data.customer_name}

Issue:
{case_data.issue_description}

Resolution:
{case_data.resolution_provided}

Status:
{case_data.overall_case_status}
"""

        return self.executor.run(

            provider=task_cfg[
                "provider"
            ],

            model=task_cfg[
                "model"
            ],

            temperature=task_cfg[
                "temperature"
            ],

            max_tokens=task_cfg[
                "max_tokens"
            ],

            prompt=prompt
        )