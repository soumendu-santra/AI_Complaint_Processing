from pathlib import Path

import pandas as pd

from src.workflow.orchestrator import (
    ComplaintWorkflow
)

from src.utils.config_loader import (
    load_config
)

from src.utils.helper import (
    get_supported_files
)

from src.utils.logger import logger


def main():

    print(
        "\nStarting Complaint Processing..."
    )

    config = load_config()

    workflow = ComplaintWorkflow(
        config
    )

    input_folder = Path(
        config["paths"]["input_folder"]
    )

    reports_data = []

    supported_extensions = config.get(
    "supported_formats",
    []
    )
    files = get_supported_files(
        input_folder,
        supported_extensions
    )
    for file_path in files:

        if file_path.suffix.lower() not in supported_extensions:
            continue

        result = workflow.process_document(
            str(file_path)
        )

        if result:
            reports_data.append(result)

    create_final_report(
        reports_data,
        config
    )

    print(
        "\nProcessing completed successfully."
    )


def create_final_report(
    rows,
    config
):

    report_path = (
        config["paths"]["report_output"]
    )

    if not rows:

        print(
            "No rows available for report."
        )

        return

    df = pd.DataFrame(rows)

    df.to_csv(
        report_path,
        index=False
    )

    logger.info(
        f"Report saved at {report_path}"
    )


if __name__ == "__main__":

    main()