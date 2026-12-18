# AI-Powered Customer Complaint Processing System

**Capstone Project 1: AI-Powered Document Processing & Business Workflow**

## Project Overview

This project automates the processing of customer complaint documents. It extracts case information, generates customer response drafts and internal management summaries, and creates a consolidated CSV report. The application supports batch processing and a Streamlit interface for reviewing results.

## Problem Statement

Manually reviewing customer complaints, recording case details, and drafting responses is time-consuming. The project demonstrates how a modular GenAI workflow can automate these tasks while reducing repeated API calls.

## Features

- Read multiple **TXT, PDF, and DOCX** complaint documents.
- Extract complaint details into a **Pydantic-validated schema**.
- Generate customer email drafts and internal case summaries.
- Use **OpenAI and Gemini** models configured separately for each task.
- Run email and summary generation in parallel, with **fallback for text-generation failures**.
- Reuse results for unchanged documents using **SHA-256-based caching** when all outputs exist.
- Produce a **consolidated CSV report** through the batch runner.
- Review processed cases through a **Streamlit dashboard**.

## Architecture

```mermaid
flowchart TD
    A[Complaint Documents] --> B[Document Loader]
    B --> C{Complete Cache Hit?}
    C -->|Yes| H[Reuse Saved Outputs]
    C -->|No| D[OpenAI Structured Extraction]
    D --> E[Pydantic Validation]
    E --> F[Customer Email]
    E --> G[Internal Case Summary]
    F --> I[Save Results and Cache]
    G --> I
    F -. failure .-> J[Configured Fallback Model]
    G -. failure .-> J
    J --> I
    H --> K[Processed Results]
    I --> K
    K --> L[Batch Runner: CSV Report]
    K --> M[Streamlit: Results Viewer]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core workflow and file handling |
| OpenAI SDK | Structured information extraction |
| Google Gen AI SDK (`google-genai`) | Email and summary generation |
| Pydantic | Structured data validation |
| Streamlit | Interactive application UI |
| Pandas | CSV reporting |
| PyYAML / python-dotenv | Configuration and environment variables |
| PyPDF2 / python-docx | Document text extraction |

## Project Structure

```text
AI_Complaint_Processing/
├── app.py                       # Streamlit interface
├── main.py                      # Batch processing and CSV report
├── template.py                  # Project structure generator
├── requirements.txt
├── README.md
├── .env.example
├── configs/
│   └── config.yaml
├── data/                        # Sample complaint documents
├── src/
│   ├── components/              # Loader, extraction, generation
│   ├── entity/schema.py         # Pydantic schema
│   ├── llm/                      # OpenAI, Gemini, factory, fallback
│   ├── utils/                    # Configuration, cache, logging
│   └── workflow/orchestrator.py
├── output/                      # Generated artifacts and report
├── cache/                       # Local cache metadata
└── logs/
```

## Setup Instructions

**Requirements:** Python (3.12 recommended), API credentials for the configured providers, and VS Code or a terminal.

1. Open the project folder in VS Code.
2. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv myenv
   .\myenv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and enter your API keys:

   ```env
   OPENAI_API_KEY=your_openai_api_key
   GOOGLE_API_KEY=your_google_api_key
   ```

5. Check the models and parameters in `configs/config.yaml`. Each task specifies its provider, model, temperature, and token limit.

**Do not commit the `.env` file or actual API keys to GitHub.**

## How to Run

**Batch processing:** Place complaint files in `data/`, then run:

```powershell
python main.py
```

This produces structured JSON, email drafts, summaries, and `output/reports/final_report.csv`.

**Streamlit application:**

```powershell
python -m streamlit run app.py
```

Upload one or more documents and click **Process Documents**. The interface provides:

- Dashboard Metrics
- Final Report Table
- Generated Documents and Structured Data
- Customer Email
- Internal Summary

**Note:** Only `main.py` generates or updates `final_report.csv`. The Streamlit interface displays the existing report.

## Sample Input and Output

**Example input: `data/complaint_001.txt`**

```text
Customer Name: Jordan Example
Email: jordan.example@example.com
Complaint Category: Billing
Issue Description: Charged twice for one subscription.
Resolution Provided: Refund initiated.
Complaint: Yes
Escalation Required: No
Supporting Document Available: Yes
Overall Case Status: In Progress
```

**Illustrative extracted result:**

```json
{
  "customer_name": "Jordan Example",
  "email": "jordan.example@example.com",
  "phone_number": null,
  "complaint_category": "Billing",
  "issue_description": "Charged twice for one subscription",
  "resolution_provided": "Refund initiated",
  "complaint": true,
  "escalation_required": false,
  "supporting_document_available": true,
  "overall_case_status": "In Progress"
}
```

Other generated artifacts:

- `output/customer_emails/complaint_001_email.txt`: email acknowledging the complaint and refund status.
- `output/case_summaries/complaint_001_summary.txt`: issue, action taken, status, and next step.
- `output/reports/final_report.csv`: consolidated case information from the batch run.

*The example is synthetic; exact generated wording may vary.*

## Key Design Decisions

- **Configuration-driven models:** Different LLMs can be selected for extraction and content generation without changing business logic.
- **Pydantic structured output:** Provides a defined schema for extracted case data.
- **Parallel tasks:** Generates customer emails and internal summaries independently after extraction.
- **Fallback support:** Uses a configured alternative model for supported text-generation tasks if the primary call fails.
- **Hash-based caching:** Avoids repeat LLM calls for unchanged documents with complete saved outputs.
- **Separate run modes:** `main.py` owns batch reporting; `app.py` focuses on interactive processing and review.

## Limitations

- Scanned/image-only PDFs need OCR, which is not included.
- AI-generated outputs may require manual validation before business use.
- Cache entries do not automatically account for changes to model or prompt configuration.
- The application saves customer email drafts but does not send them.
- Structured extraction uses OpenAI; cross-provider structured extraction fallback is not implemented.

## Demonstration and Submission

The demonstration covers batch processing, the CSV report, Streamlit multi-file upload, structured outputs, email and summary generation, and cache reuse. The GitHub repository should include the source code, `README.md`, `requirements.txt`, `configs/config.yaml`, `.env.example`, an architecture diagram, and synthetic sample data.

**API keys, actual customer information, logs, and local cache files must not be committed.**
