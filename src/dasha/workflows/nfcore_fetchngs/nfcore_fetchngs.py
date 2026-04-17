import os
import textwrap
from pathlib import Path

import typer
import yaml

from dasha.workflows.workflow import GenericNFCoreWorkflow


class NFCoreFetchNGS(GenericNFCoreWorkflow):
    def __init__(self, rev):
        super().__init__(
            wf_name="nf-core/fetchngs",
            revision="1.12.0",
        )

    def setup(self) -> None:
        super().setup()
        params_dict: dict[str, str] = {
            "email": self.email or "",
            "input": "ids.csv",
            "outdir": f"../{self.output_folder.name}",
        }
        self.params_file.write_text(data=yaml.dump(params_dict, sort_keys=False))

        command: str = textwrap.dedent(
            text=f"""\
                NXF_VER=24.10.5 \\
                nohup nextflow run {self.wf_name} \\
                    -revision {self.revision} \\
                    -profile podman \\
                    -resume \\
                    -params-file params.yaml \\
                > nohup-nextflow.out \\
                2> nohup-nextflow.err
            """
        )

        nxf_assets = os.environ.get(key="NXF_ASSETS")
        print(nxf_assets)
        if nxf_assets != "":
            command: str = (
                textwrap.dedent(
                    text=f"""
            NXF_ASSETS={nxf_assets} \\
                """
                )
                + command
            )

        self.nextflow_command_file.write_text(data=command)
        Path(self.run_folder / "ids.csv").touch()


app: typer.Typer = typer.Typer()


@app.command()
def setup(rev: str = "1.12.0") -> None:
    """Set up the nf-core/fetchngs workflow."""
    workflow = NFCoreFetchNGS(rev=rev)
    workflow.setup()
