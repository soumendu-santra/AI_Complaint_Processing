from pathlib import Path


def get_supported_files(
    input_folder,
    supported_extensions=None
):
    """
    Returns all supported files from data folder.
    """

    if supported_extensions is None:

        supported_extensions = [
            ".pdf",
            ".docx",
            ".txt"
        ]

    input_path = Path(input_folder)

    return [

        file

        for file in input_path.iterdir()

        if file.is_file()
        and file.suffix.lower()
        in supported_extensions
    ]


def create_directory(path):

    Path(path).mkdir(
        parents=True,
        exist_ok=True
    )