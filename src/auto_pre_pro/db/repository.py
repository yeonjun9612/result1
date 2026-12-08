import pandas as pd
from auto_pre_pro.db.connection import get_engine
from sqlalchemy import text
from auto_pre_pro.core.paths import SQL_DIR

def read_sql_file(filename):
    # SQL_DIR을 기준으로 SQL 파일을 찾는다.
    sql_file = SQL_DIR / filename
    return sql_file.read_text(encoding="utf-8")


def get_machines():
    engine = get_engine()
    query = read_sql_file("machine/machines.sql")
    return pd.read_sql(query, engine)

def get_machine_summary():
    engine = get_engine()
    query = read_sql_file("machine/machine_summary.sql")
    return pd.read_sql(query, engine)

def get_machines_by_model(model):
    engine = get_engine()
    query = read_sql_file("machine/machines_by_model.sql")
    # SQL의 :model에 사용할 값을 별도로 전달한다.
    return pd.read_sql(text(query), engine, params={"model": model})

def get_failures():
    engine = get_engine()
    query = read_sql_file("failure/failures.sql")
    return pd.read_sql(query, engine)

def get_maintenance():
    engine = get_engine()
    query = read_sql_file("maintenance/maintenance.sql")
    return pd.read_sql(query, engine)

def get_machine_failures():
    engine = get_engine()
    query = read_sql_file("analysis/machine_failures.sql")
    return pd.read_sql(query, engine)

def get_failure_summary():
    engine = get_engine()
    query = read_sql_file("failure/failure_summary.sql")
    return pd.read_sql(query, engine)

def get_failure_by_machine():
    engine = get_engine()
    query = read_sql_file("failure/failure_by_machine.sql")
    return pd.read_sql(query, engine)

def get_maintenance_summary():
    engine = get_engine()
    query = read_sql_file("maintenance/maintenance_summary.sql")
    return pd.read_sql(query, engine)

def get_failures_by_period(start_date, end_date):
    engine = get_engine()
    query = read_sql_file("failure/failures_by_period.sql")
    return pd.read_sql(
        text(query),
        engine,
        params={"start_date": start_date, "end_date": end_date},
    )