from src.collectors.cmed.download_pmc import PMCDownloader
from src.collectors.cmed.download_pmvg import PMVGDownloader

from src.collectors.anvisa.download_fabricantes import FabricantesDownloader
from src.collectors.anvisa.download_cbpf import CbpfDownloader
from src.collectors.anvisa.download_registros import RegistrosDownloader


CMED_COLLECTORS = [
    PMCDownloader(),
    PMVGDownloader(),
]

ANVISA_COLLECTORS = [
    FabricantesDownloader(),
    CbpfDownloader(),
    RegistrosDownloader(),
]
