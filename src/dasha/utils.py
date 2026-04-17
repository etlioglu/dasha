from pathlib import Path

from dasha.message_manager import MessageManager

def create_folder(folder_path: Path) -> None:
    """Create a folder.

    Parameters
    ----------
    folder_path : Path
        Path to the folder of interest

    """
    try:
        folder_path.mkdir()
        MessageManager.echo(
            message=f'Directory "{folder_path}" created successfully.',
            message_type="success",
        )
    except FileExistsError:
        MessageManager.echo(
            message=f'Directory "{folder_path}" already exists, aborting! You can remove or rename "{folder_path}" '
            "and try again.",
            message_type="fail",
        )
        # sys.exit()
    except PermissionError:
        MessageManager.echo(
            message=f'Directory "{folder_path.parent}" is not writable, aborting!'
        )
        # sys.exit()

def normalize_workflow_name(name: str) -> str:
    return name.replace("-", "").replace("/", "_")
