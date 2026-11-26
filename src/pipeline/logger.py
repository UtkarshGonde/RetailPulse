
import logging
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]
log_directory = project_root / "logs"

log_directory.mkdir(parents=True, exist_ok=True)

log_file = log_directory / "pipeline.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ],
    force=True
)

logger = logging.getLogger("RetailPulse")
