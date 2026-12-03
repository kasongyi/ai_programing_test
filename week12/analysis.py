
def 정제(df):
    작업 = df.copy()  # 원본을 보존하기 위해 복사

    print("시작:", len(작업))

    # 점수가 비어 있는 행 삭제
    작업 = 작업.dropna(subset=["점수"])
    print("빈 칸 제거:", len(작업))

    # 완전히 같은 행은 하나만 남김
    작업 = 작업.drop_duplicates()
    print("중복 제거:", len(작업))

    # 반과 과목의 앞뒤 공백 제거
    작업["반"] = 작업["반"].str.strip()
    작업["과목"] = 작업["과목"].str.strip()

    # 점수가 0~100 범위 밖인 행 삭제
    작업 = 작업[(작업["점수"] >= 0) & (작업["점수"] <= 100)]
    print("범위 밖 제거:", len(작업))

    return 작업


def 수학필터(df):
    결과 = df[df["과목"] == "수학"]
    print("수학 행 수:", len(결과))
    return 결과


def 반별과목평균(df):
    # 반별 점수 평균
    print(df.groupby("반")["점수"].mean())

    # 과목과 반을 기준으로 한 점수 평균
    print(df.groupby(["과목", "반"])["점수"].mean())


def 반별통계(df):
    결과 = df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)

    print(결과)
    return 결과


def 반별평균(df):
    return df.groupby("반")["점수"].mean()