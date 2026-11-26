
from datetime import datetime
from sqlalchemy import text
from src.database.connection import engine


def start_pipeline_run(pipeline_name):
    start_time = datetime.now()

    query = text("""
        INSERT INTO pipeline_runs (
            pipeline_name,
            start_time,
            status
        )
        VALUES (
            :pipeline_name,
            :start_time,
            'RUNNING'
        )
        RETURNING run_id
    """)

    with engine.begin() as connection:
        run_id = connection.execute(
            query,
            {
                "pipeline_name": pipeline_name,
                "start_time": start_time
            }
        ).scalar()

    return run_id, start_time


def finish_pipeline_run(
    run_id,
    start_time,
    status,
    failed_stage=None,
    error_message=None
):
    end_time = datetime.now()

    duration = round(
        (end_time - start_time).total_seconds(),
        2
    )

    query = text("""
        UPDATE pipeline_runs
        SET
            end_time = :end_time,
            status = :status,
            failed_stage = :failed_stage,
            duration_seconds = :duration,
            error_message = :error_message
        WHERE run_id = :run_id
    """)

    with engine.begin() as connection:
        connection.execute(
            query,
            {
                "run_id": run_id,
                "end_time": end_time,
                "status": status,
                "failed_stage": failed_stage,
                "duration": duration,
                "error_message": error_message
            }
        )

def save_data_quality_run(pipeline_run_id, report):
    summary_query = text("""
        INSERT INTO data_quality_runs (
            pipeline_run_id,
            generated_at,
            total_records,
            valid_records,
            rejected_records,
            quality_score
        )
        VALUES (
            :pipeline_run_id,
            :generated_at,
            :total_records,
            :valid_records,
            :rejected_records,
            :quality_score
        )
        RETURNING quality_run_id
    """)

    checks_query = text("""
        INSERT INTO data_quality_checks (
            quality_run_id,
            check_name,
            failed_records,
            check_status
        )
        VALUES (
            :quality_run_id,
            :check_name,
            :failed_records,
            :check_status
        )
    """)

    with engine.begin() as connection:
        quality_run_id = connection.execute(
            summary_query,
            {
                "pipeline_run_id": pipeline_run_id,
                "generated_at": datetime.fromisoformat(
                    report["generated_at"]
                ),
                "total_records": report["total_records"],
                "valid_records": report["valid_records"],
                "rejected_records": report["rejected_records"],
                "quality_score": report["data_quality_score"]
            }
        ).scalar()

        for check in report["checks"]:
            connection.execute(
                checks_query,
                {
                    "quality_run_id": quality_run_id,
                    "check_name": check["check_name"],
                    "failed_records": check["failed_records"],
                    "check_status": check["status"]
                }
            )

    return quality_run_id