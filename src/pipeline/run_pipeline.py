
import subprocess
import sys
import time
from pathlib import Path
from src.pipeline.logger import logger
from src.pipeline.run_tracker import (
    start_pipeline_run,
    finish_pipeline_run
)

project_root = Path(__file__).resolve().parents[2]

pipeline_steps = [
    ("Automated Testing", "pytest"),
    ("Product Scraping", "src.scraper.scrape_all_pages"),
    ("Data Cleaning", "src.transformation.clean_products"),
    ("Data Quality Validation", "src.quality.validate_products"),
    ("Data Quality Check Report", "src.quality.generate_quality_report"),
    ("Loading Staging Table", "src.ingestion.load_staging"),
    ("Incremental MERGE", "src.ingestion.merge_products")
]

pipeline_name = "RetailPulse ETL Pipeline"
pipeline_start = time.time()
failed_stage = None

run_id, start_time = start_pipeline_run(pipeline_name)

logger.info("Pipeline run started | Run ID: %s", run_id)

try:
    for step_name, module_name in pipeline_steps:
        step_start = time.time()
        failed_stage = step_name

        logger.info("Starting: %s", step_name)

        if module_name == "pytest":
            command = [
                sys.executable,
                "-m",
                "pytest",
                "tests/",
                "-v"
            ]
        else:
            command = [sys.executable, "-m", module_name]



        if module_name == "src.quality.generate_quality_report":
            command.append(str(run_id))


        subprocess.run(
            command,
            cwd=project_root,
            check=True
        )

        duration = round(time.time() - step_start, 2)

        logger.info(
            "Completed: %s | Duration: %s seconds",
            step_name,
            duration
        )

    total_duration = round(time.time() - pipeline_start, 2)

    finish_pipeline_run(
        run_id,
        start_time,
        "SUCCESS"
    )

    logger.info(
        "Pipeline completed successfully | Run ID: %s | Duration: %s seconds",
        run_id,
        total_duration
    )

except Exception as error:
    total_duration = round(time.time() - pipeline_start, 2)

    finish_pipeline_run(
        run_id,
        start_time,
        "FAILED",
        failed_stage,
        str(error)
    )

    logger.exception(
        "Pipeline failed | Run ID: %s | Failed stage: %s | Duration: %s seconds",
        run_id,
        failed_stage,
        total_duration
    )

    raise
