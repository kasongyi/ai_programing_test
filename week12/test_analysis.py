import pandas as pd
from analysis import 정제, 반별평균

# 파일 읽기는 맨 위에서 한 번만 실행
원본 = pd.read_csv("scores_2026.csv")
미니원본 = pd.read_csv("mini.csv")

def test_정제_후_행수():
    결과 = 정제(원본)
    assert len(결과) == 100

def test_반_종류():
    결과 = 정제(원본)
    assert sorted(결과["반"].unique()) == ["1반", "2반"]

def test_반별_점수합계():
    결과 = 정제(원본)
    반별합계 = 결과.groupby("반")["점수"].sum().sum()
    전체합계 = 결과["점수"].sum()
    assert 반별합계 == 전체합계

def test_미니데이터_1반평균():
    결과 = 정제(미니원본)
    평균 = 반별평균(결과)
    assert 평균["1반"] == 80.0