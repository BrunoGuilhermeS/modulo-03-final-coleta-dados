from pathlib import Path
import urllib.request


class FabricantesDownloader:

    BASE_URL = "https://dados.anvisa.gov.br/dados/"
    FILE_NAME = "TA_FABRICANTE_MEDICAMENTO_IFA.CSV"

    def __init__(self):

        self.output_dir = (
            Path(__file__).resolve()
            .parents[3]
            / "data"
            / "raw"
            / "anvisa"
            / "fabricantes"
        )

        self.output_dir.mkdir(parents=True, exist_ok=True)

    def build_url(self):
        return self.BASE_URL + self.FILE_NAME

    def download(self):

        url = self.build_url()
        destination = self.output_dir / self.FILE_NAME

        print(f"Baixando fabricantes:\n{url}")

        urllib.request.urlretrieve(url, destination)

        print(f"Salvo em:\n{destination}")

        return destination