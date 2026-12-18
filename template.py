import os

folders = [

    "configs",

    "data",

    "logs",

    "output",

    "output/structured_data",

    "output/customer_emails",

    "output/case_summaries",

    "output/reports",

    "src",

    "src/components",

    "src/entity",

    "src/llm",

    "src/utils",

    "src/workflow",

    "cache"
]

files = [

    "configs/config.yaml",

    "src/components/document_loader.py",
    "src/components/extractor.py",
    "src/components/email_generator.py",
    "src/components/summary_generator.py",

    "src/entity/schema.py",

    "src/llm/openai_client.py",
    "src/llm/gemini_client.py",
    "src/llm/llm_factory.py",
    "src/llm/llm_executor.py",

    "src/utils/logger.py",
    "src/utils/config_loader.py",
    "src/utils/helper.py",
    "src/utils/report_generator.py",

    "src/workflow/orchestrator.py",
    "cache/processed_files.json",
    "main.py",
    ".env",
    "README.md"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:

    with open(file, "w") as f:
        pass

print("Project Structure Created Successfully")