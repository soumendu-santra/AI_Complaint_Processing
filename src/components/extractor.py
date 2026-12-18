from src.entity.schema import ComplaintCase
from src.llm.llm_factory import LLMFactory


class ComplaintExtractor:

    def __init__(self, config):

        self.config = config

    def extract(self, document_text):

        task_cfg = self.config["tasks"]["extraction"]

        provider = task_cfg["provider"]

        llm = LLMFactory.get_client(
            provider
        )

        # Structured output currently uses OpenAI
        if provider != "openai":

            raise ValueError(
                "Structured extraction is currently implemented using OpenAI."
            )

        prompt = f"""
Extract the following fields from the complaint document.

Fields:

- customer_name
- email
- phone_number
- complaint_category
- issue_description
- resolution_provided
- complaint
- escalation_required
- supporting_document_available
- overall_case_status

Rules:

1. Do not invent values.
2. Use null when information is missing.
3. Return booleans for Yes/No fields.
4. Extract only information present in the document.

Document:

{document_text}
"""

        complaint_case = llm.extract_structured(

            prompt=prompt,

            response_model=ComplaintCase,

            model=task_cfg["model"]
        )

        return complaint_case