from pathlib import Path
import urllib.request


class CbpfDownloader:

    BASE_URL = "https://dados.anvisa.gov.br/dados/CONSULTAS/EMPRESA_FISCALIZACAO_PRODUTO/"
    FILE_NAME = "TA_CONSULTA_CBPF_MEDICAMENTO_DETALHE.CSV"

    def __init__(self):

        self.output_dir = (
            Path(__file__).resolve()
            .parents[3]
            / "data"
            / "raw"
            / "anvisa"
            / "cbpf"
        )

        self.output_dir.mkdir(parents=True, exist_ok=True)

    def build_url(self):

        return self.BASE_URL + self.FILE_NAME

    def download(self):

        url = self.build_url()
        destination = self.output_dir / self.FILE_NAME

        print(f"Baixando CBPF:\n{url}")

        urllib.request.urlretrieve(url, destination)

        print(f"Salvo em:\n{destination}")

        return destination