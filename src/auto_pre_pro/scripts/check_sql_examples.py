from auto_pre_pro.db.repository import (
    get_failure_summary,
    get_failure_by_machine,
    get_maintenance_summary
)

def main():
    df = get_failure_summary()
    print("고장 유형별 건수")
    print(df)
    print("고장 기록 합계:", df["failure_count"].sum())

    df = get_failure_by_machine()
    print("설비별 고장 건수")
    print(df.head())
    print("고장 기록 합계:", df["failure_count"].sum())

    df = get_maintenance_summary()
    print("부품별 정비 건수")
    print(df)
    print("정비 기록 합계:", df["maintenance_count"].sum())

if __name__ == "__main__":
    main()