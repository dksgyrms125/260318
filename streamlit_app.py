import streamlit as st

st.set_page_config(page_title="🎈 My new app", layout="wide")

st.sidebar.title("페이지 내비게이션")
page = st.sidebar.radio("이동할 페이지를 선택하세요", ["홈", "자기소개", "제곱", "데이터 시각화"])

st.title("🎈 My new app")

st.write("이곳은 같은 창 내에서 이동하는 방식입니다. 아래에서 페이지를 전환하세요.")


def show_home():
    st.subheader("홈")
    st.write("왼쪽 사이드바에서 다른 페이지를 선택하면 같은 창 안에서 표시가 교체됩니다.")


def show_intro():
    st.subheader("자기소개")
    st.markdown("- 이름: 홍길동\n- 직무: 데이터 분석가\n- 관심 분야: 데이터 시각화, 머신러닝\n- 목표: 실전형 데이터 제품 제작")


def show_square():
    st.subheader("제곱 계산기")
    x = st.number_input("숫자를 입력하세요", value=2.0)
    if st.button("제곱 계산"):
        st.success(f"{x}의 제곱은 {x**2}입니다")


def show_data_visualization():
    st.subheader("데이터 시각화")
    st.write("기존 `pages/3_데이터_시각화.py`의 내용을 여기에 통합하여 같은 창에서 볼 수 있습니다.")
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    x = np.linspace(0, 2 * np.pi, 200)
    y = np.sin(x)
    fig, ax = plt.subplots()
    ax.plot(x, y, label="sin(x)")
    ax.legend()
    st.pyplot(fig)


if page == "홈":
    show_home()
elif page == "자기소개":
    show_intro()
elif page == "제곱":
    show_square()
elif page == "데이터 시각화":
    show_data_visualization()

