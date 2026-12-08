from auto_pre_pro.db.repository import get_failures, get_machine_failures, get_machines

def main():
    df = get_machine_failures()
    print(df.head())
    # 행 수와 열 수를 함께 확인한다.
    print("행 수, 열 수:", df.shape)
    print("원본 고장 기록 수:", len(get_failures()))
    print("결과의 설비 수:", df["machine_id"].nunique())
    # 전체 설비 수와 JOIN 결과의 설비 수를 비교한다.
    print("전체 설비 수:", len(get_machines()))

if __name__ == "__main__":
    main()