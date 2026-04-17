import os
from datetime import datetime
from pathlib import Path

from dasha import utils


class GenericNFCoreWorkflow:
    def __init__(self, wf_name, revision):
        self.wf_name: str = wf_name
        self.revision: str = revision

        normalized_wf_name: str = utils.normalize_workflow_name(name=wf_name)
        self.wf_folder: Path = Path(normalized_wf_name)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.run_folder: Path = self.wf_folder / f"{self.wf_folder}_run_{timestamp}"
        self.params_file: Path = self.run_folder / "params.yaml"
        self.nextflow_command_file: Path = self.run_folder / "nextflow_command.txt"
        self.output_folder: Path = (
            self.wf_folder / f"{self.wf_folder}_output_{timestamp}"
        )
        self.email: str | None = os.environ.get(key="EMAIL")

    def setup(self):
        utils.create_folder(folder_path=self.wf_folder)
        utils.create_folder(folder_path=self.run_folder)
        utils.create_folder(folder_path=self.output_folder)
