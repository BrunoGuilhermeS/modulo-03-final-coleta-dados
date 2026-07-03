from pathlib import Path
import urllib.request


class RegistrosDownloader:

    BASE_URL = "https://dados.anvisa.gov.br/dados/"
    FILE_NAME = "TA_PRODUTO_SAUDE_SITE.csv"

    def __init__(self):

        self.output_dir = (
            Path(__file__).resolve()
            .parents[3]
            / "data"
            / "raw"
            / "anvisa"
            / "registros"
        )

        self.output_dir.mkdir(parents=True, exist_ok=True)

    def build_url(self):

        return self.BASE_URL + self.FILE_NAME

    def download(self):

        url = self.build_url()
        destination = self.output_dir / self.FILE_NAME

        print(f"Baixando registros:\n{url}")

        urllib.request.urlretrieve(url, destination)

        print(f"Salvo em:\n{destination}")

        return destination