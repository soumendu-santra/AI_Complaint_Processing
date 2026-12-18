# ==========================================================
# REPORT GENERATOR
# Generates consolidated CSV from extracted complaint data
# ==========================================================

import logging
from pathlib import Path

import pandas as pd

from src.entity.schema import ComplaintCase


logger = logging.getLogger(__name__)


class ReportGenerator:

    COLUMNS = [
        "file_name",
        "customer_name",
        "category",
        "status",
        "escalation"
    ]

    def __init__(self, config):

        self.structured_dir = Path(
            config["paths"]["structured_data"]
        )

        self.report_path = Path(
            config["paths"]["report_output"]
        )

    def generate(self):

        rows = []

        # Read previously extracted structured data
        for json_file in sorted(
            self.structured_dir.glob("*.json")
        ):

            try:

                # Validate the cached JSON using Pydantic
                case = ComplaintCase.model_validate_json(
                    json_file.read_text(encoding="utf-8")
                )

                rows.append({

                    "file_name": json_file.stem,

                    "customer_name": case.customer_name,

                    "category": case.complaint_category,

                    "status": case.overall_case_status,

                    "escalation": case.escalation_required

                })

            except Exception:

                logger.exception(
                    "Failed reading report data: %s",
                    json_file
                )

        # Always preserve column headers
        df = pd.DataFrame(
            rows,
            columns=self.COLUMNS
        )

        self.report_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            self.report_path,
            index=False
        )

        return df