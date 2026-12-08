from auto_pre_pro.db.repository import get_machine_summary

def main():
    df = get_machine_summary()
    print(df)
    print("설비 수 합계:", df["machine_count"].sum())

if __name__ == "__main__":
    main()
    