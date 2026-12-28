
import logging
from pathlib import Path

# 1. Define where the log file will be saved
project_root = Path(__file__).resolve().parent.parent
log_file = project_root / "sample_logs" / "demo.log"

# 2. Configure the logger
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    force=True,
)

logger = logging.getLogger(__name__)

# 3. Simulate normal traffic
logger.info("Application started")
logger.info("User logged in successfully")
logger.info("Request processed successfully")
logger.info("Health check passed")

# 4. Simulate four failures

# Database down
logger.error("Database connection refused")

# Wrong credentials
logger.error("Authentication failed: invalid credentials")

# Upstream timeout
logger.error("Upstream service request timed out")

# Out of memory
logger.critical("Out of memory: memory allocation failed")

# 5. Display success message
print(f"Logs generated at: {log_file}")
