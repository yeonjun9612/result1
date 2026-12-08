from auto_pre_pro.db.repository import get_failures

def main():
    df = get_failures()
    print(df.head())
    print("행 수, 열 수:", df.shape)
    print("열 이름:", df.columns.tolist())

if __name__ == "__main__":
    main()
    