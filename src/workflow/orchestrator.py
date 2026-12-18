# src/workflow/orchestrator.py

import json

from pathlib import Path

from concurrent.futures import (
    ThreadPoolExecutor
)

from src.components.document_loader import (
    DocumentLoader
)

from src.components.extractor import (
    ComplaintExtractor
)

from src.components.email_generator import (
    EmailGenerator
)

from src.components.summary_generator import (
    SummaryGenerator
)

from src.entity.schema import (
    ComplaintCase
)

from src.utils.cache_manager import (
    CacheManager
)

from src.utils.logger import (
    logger
)


class ComplaintWorkflow:

    def __init__(self, config):

        self.config = config

        self.extractor = ComplaintExtractor(
            config
        )

        self.email_generator = EmailGenerator(
            config
        )

        self.summary_generator = SummaryGenerator(
            config
        )

        self.cache = (
            CacheManager.load_cache()
        )

    def process_document(
        self,
        file_path
    ):

        try:

            file_path = Path(file_path)

            file_stem = file_path.stem

            file_hash = (
                CacheManager.calculate_hash(
                    file_path
                )
            )

            # ===================================
            # COMPLETE CACHE HIT
            # ===================================

            if (
                self.config["cache"]["enabled"]
                and
                self.config["cache"][
                    "skip_llm_if_processed"
                ]
                and
                self.is_fully_processed(
                    file_hash,
                    file_stem
                )
            ):

                logger.info(
                    f"Cache hit: {file_stem}"
                )

                print(
                    f"Skipping LLMs -> {file_stem}"
                )

                complaint_case = (
                    self.load_cached_case(
                        file_stem
                    )
                )

                return {

                    "file_name":
                        file_stem,

                    "customer_name":
                        complaint_case.customer_name,

                    "category":
                        complaint_case.complaint_category,

                    "status":
                        complaint_case.overall_case_status,

                    "escalation":
                        complaint_case.escalation_required
                }

            # ===================================
            # DOCUMENT LOAD
            # ===================================

            logger.info(
                f"Processing {file_stem}"
            )

            text = DocumentLoader.load(
                str(file_path)
            )

            # ===================================
            # OPENAI EXTRACTION
            # ===================================

            complaint_case = (
                self.extractor.extract(
                    text
                )
            )

            # ===================================
            # PARALLEL EMAIL + SUMMARY
            # ===================================

            with ThreadPoolExecutor(
                max_workers=2
            ) as executor:

                email_future = executor.submit(
                    self.email_generator.generate,
                    complaint_case
                )

                summary_future = executor.submit(
                    self.summary_generator.generate,
                    complaint_case
                )

                email = (
                    email_future.result()
                )

                summary = (
                    summary_future.result()
                )

            # ===================================
            # SAVE OUTPUTS
            # ===================================

            self.save_structured_data(
                file_stem,
                complaint_case
            )

            self.save_email(
                file_stem,
                email
            )

            self.save_summary(
                file_stem,
                summary
            )

            # ===================================
            # UPDATE CACHE
            # ===================================

            self.cache[file_hash] = {

                "file_name":
                    file_stem,

                "structured_output":
                    f"{file_stem}.json",

                "email_output":
                    f"{file_stem}_email.txt",

                "summary_output":
                    f"{file_stem}_summary.txt"
            }

            CacheManager.save_cache(
                self.cache
            )

            logger.info(
                f"Completed {file_stem}"
            )

            return {

                "file_name":
                    file_stem,

                "customer_name":
                    complaint_case.customer_name,

                "category":
                    complaint_case.complaint_category,

                "status":
                    complaint_case.overall_case_status,

                "escalation":
                    complaint_case.escalation_required
            }

        except Exception as e:

            logger.error(
                f"{file_path}: {e}"
            )

            print(
                f"Error: {e}"
            )

            return None

    def is_fully_processed(
        self,
        file_hash,
        file_stem
    ):

        if file_hash not in self.cache:
            return False

        structured_file = (

            Path(
                self.config["paths"][
                    "structured_data"
                ]
            )
            /
            f"{file_stem}.json"
        )

        email_file = (

            Path(
                self.config["paths"][
                    "email_output"
                ]
            )
            /
            f"{file_stem}_email.txt"
        )

        summary_file = (

            Path(
                self.config["paths"][
                    "summary_output"
                ]
            )
            /
            f"{file_stem}_summary.txt"
        )

        return (

            structured_file.exists()

            and

            email_file.exists()

            and

            summary_file.exists()
        )

    def load_cached_case(
        self,
        file_stem
    ):

        json_file = (

            Path(
                self.config["paths"][
                    "structured_data"
                ]
            )
            /
            f"{file_stem}.json"
        )

        with open(
            json_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        return ComplaintCase(
            **data
        )

    def save_structured_data(
        self,
        file_stem,
        complaint_case
    ):

        output_dir = Path(
            self.config["paths"][
                "structured_data"
            ]
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            output_dir /
            f"{file_stem}.json"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(

                complaint_case.model_dump(),

                file,

                indent=4
            )

    def save_email(
        self,
        file_stem,
        email
    ):

        email_dir = Path(
            self.config["paths"][
                "email_output"
            ]
        )

        email_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            email_dir /
            f"{file_stem}_email.txt"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(email)

    def save_summary(
        self,
        file_stem,
        summary
    ):

        summary_dir = Path(
            self.config["paths"][
                "summary_output"
            ]
        )

        summary_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            summary_dir /
            f"{file_stem}_summary.txt"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(summary)