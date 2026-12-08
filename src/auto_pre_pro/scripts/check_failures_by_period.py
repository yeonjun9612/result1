from auto_pre_pro.db.repository import get_failures_by_period

def main():
    df = get_failures_by_period("2015-01-01", "2015-02-01")

    print(df.head())
    print("행 수, 열 수:", df.shape)
    print("열 이름:", df.columns.tolist())

    if df.empty:
        print("이 기간에는 고장 기록이 없습니다.")
    else:
        print("최초 시각:", df["datetime"].min())
        print("마지막 시각:", df["datetime"].max())

if __name__ == "__main__":
    main()
    