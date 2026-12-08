from auto_pre_pro.db.repository import get_machines_by_model

def main():
    df = get_machines_by_model("model3")
    print(df.head())
    print("행 수, 열 수:", df.shape)
    print("조회된 모델:", df["model"].unique())

if __name__ == "__main__":
    main()
    