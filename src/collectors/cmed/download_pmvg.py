from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


class PMVGDownloader:

    PAGE_URL = "https://www.gov.br/anvisa/pt-br/assuntos/medicamentos/cmed/precos"

    FILE_PATTERN = "xls_conformidade_gov"

    def __init__(self):

        self.output_dir = (
            Path(__file__).resolve()
            .parents[3]     # ajuste conforme sua estrutura
            / "data"
            / "raw"
            / "cmed"
        )

        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.headers = {
            "User-Agent": "Mozilla/5.0"
        }

    def find_download_link(self):

        response = requests.get(
            self.PAGE_URL,
            headers=self.headers,
            timeout=30
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for a in soup.find_all("a", href=True):

            href = a["href"]

            if self.FILE_PATTERN in href:

                return urljoin(self.PAGE_URL, href)

        raise FileNotFoundError(
            "Arquivo PMVG não encontrado na página."
        )

    def download(self):

        print("Localizando arquivo PMVG...")

        download_url = self.find_download_link()

        print(f"Arquivo encontrado:\n{download_url}")

        response = requests.get(
            download_url,
            headers=self.headers,
            timeout=60
        )

        response.raise_for_status()

        destination = self.output_dir / "PMVG.xlsx"

        with open(destination, "wb") as file:

            file.write(response.content)

        print(f"Arquivo salvo em:\n{destination}")

        return destination