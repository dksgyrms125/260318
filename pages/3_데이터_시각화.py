import os
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from scipy import stats
from matplotlib import font_manager

# 한글 폰트 설정 (fonts 디렉터리에 NotoSansKR-Black.ttf 존재해야 함)
FONT_FILENAME = 'NotoSansKR-Black.ttf'
FONT_PATH = os.path.join(os.path.abspath(os.path.dirname(__file__)), '..', 'fonts', FONT_FILENAME)
if os.path.exists(FONT_PATH):
    font_manager.fontManager.addfont(FONT_PATH)
    plt.rcParams['font.family'] = 'Noto Sans KR'
    plt.rcParams['axes.unicode_minus'] = False
else:
    st.warning(f'한글 폰트 파일을 찾을 수 없습니다: {FONT_PATH} (기본 시스템 폰트 사용)')

st.set_page_config(page_title='데이터 시각화', layout='wide')

st.title('데이터 시각화 데모 (한글 라벨)')
st.write('여러 가지 수학 라이브러리를 사용해 그래프를 그리고 한글로 모든 축, 제목, 범례를 표시합니다.')

# 1) NumPy와 Matplotlib: 사인/코사인 곡선
st.header('1. NumPy + Matplotlib: 삼각 함수')

x = np.linspace(0, 2 * np.pi, 400)
y_sin = np.sin(x)
y_cos = np.cos(x)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y_sin, label='사인 (sin)', color='tab:blue')
ax.plot(x, y_cos, label='코사인 (cos)', color='tab:orange')
ax.set_title('사인 및 코사인 함수', fontsize=16)
ax.set_xlabel('x (라디안)', fontsize=12)
ax.set_ylabel('함수값', fontsize=12)
ax.legend(title='함수')
ax.grid(True)

st.pyplot(fig)

# 2) scipy stats: 정규분포, 커널밀도추정
st.header('2. SciPy 통계 + Seaborn: 정규분포 및 KDE')

np.random.seed(42)
데이터 = np.concatenate([
    np.random.normal(loc=0, scale=1.0, size=1000),
    np.random.normal(loc=3, scale=0.8, size=700),
])

fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(데이터, bins=40, kde=True, stat='density', color='skyblue', edgecolor='gray', ax=ax)
ax.set_title('혼합 정규분포 히스토그램 (KDE 포함)', fontsize=16)
ax.set_xlabel('값', fontsize=12)
ax.set_ylabel('밀도', fontsize=12)
ax.text(2.5, 0.45, 'SciPy KDE와 Seaborn 시각화', fontsize=12, bbox=dict(facecolor='white', alpha=0.7))

st.pyplot(fig)

# ACF/PACF를 scipy.signal로 계산 (pseudo)
st.subheader('2-1. SciPy: 정규성 검정 및 통계량')

shapiro = stats.shapiro(데이터)
ttest = stats.ttest_1samp(데이터, popmean=0)

st.markdown(f"- 샤피로-윌크 검정 p값: {shapiro.pvalue:.4f} (통상 0.05 기준)\n- 단일표본 t-검정 t값: {ttest.statistic:.4f}, p값: {ttest.pvalue:.4f}")

# 3) pandas + seaborn: 범주형 데이터 박스 플롯
st.header('3. pandas + seaborn: 그룹별 박스플롯')

np.random.seed(24)
데이터프레임 = pd.DataFrame({
    '그룹': np.repeat(['A', 'B', 'C'], 120),
    '점수': np.hstack([
        np.random.normal(70, 10, 120),
        np.random.normal(75, 8, 120),
        np.random.normal(65, 12, 120),
    ])
})

fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.boxplot(x='그룹', y='점수', data=데이터프레임, palette='Set2', ax=ax2)
ax2.set_title('그룹별 점수 분포', fontsize=16)
ax2.set_xlabel('그룹', fontsize=12)
ax2.set_ylabel('점수', fontsize=12)

st.pyplot(fig2)

# 4) plotly express: 산점도 + 컬러 맵
st.header('4. Plotly Express: 산점도 & 컬러바')

np.random.seed(99)
plotly_df = pd.DataFrame({
    '길이': np.random.normal(5, 1.2, 300),
    '무게': np.random.normal(30, 5, 300),
    '속도': np.random.normal(15, 3, 300),
    '카테고리': np.random.choice(['X', 'Y', 'Z'], size=300)
})

fig3 = px.scatter(
    plotly_df,
    x='길이',
    y='무게',
    color='속도',
    symbol='카테고리',
    title='길이-무게 관계 산점도 (속도 색상 표시)',
    labels={'길이':'길이 (m)', '무게':'무게 (kg)', '속도':'속도 (m/s)', '카테고리':'카테고리'}
)
fig3.update_layout(title_font_size=18)

st.plotly_chart(fig3, use_container_width=True)

# 5) 고급: Fourier 변환 및 신호 시각화
st.header('5. NumPy + SciPy: FFT 신호 분석')

fs = 400
t = np.arange(0, 2.0, 1/fs)
signal = 2.5*np.sin(2*np.pi*5*t) + 1.5*np.sin(2*np.pi*15*t) + 0.8*np.random.normal(size=t.shape)

frequencies = np.fft.rfftfreq(len(t), d=1/fs)
spectrum = np.abs(np.fft.rfft(signal))

fig4, (ax4, ax5) = plt.subplots(2, 1, figsize=(10, 8))
fig4.subplots_adjust(hspace=0.35)  # 두 서브플롯 사이 간격 확대
ax4.plot(t, signal, color='mediumseagreen')
ax4.set_title('시간 영역 신호', fontsize=14)
ax4.set_xlabel('시간 (초)', fontsize=12)
ax4.set_ylabel('진폭', fontsize=12)

ax5.plot(frequencies, spectrum, color='tomato')
ax5.set_title('주파수 영역 스펙트럼', fontsize=14)
ax5.set_xlabel('주파수 (Hz)', fontsize=12)
ax5.set_ylabel('진폭', fontsize=12)
ax5.set_xlim(0, 50)

st.pyplot(fig4)

# 결론
st.markdown('---')
st.subheader('요약')
st.write(
    '이 페이지는 NumPy, pandas, SciPy, matplotlib, seaborn, plotly를 사용하여 한글 제목/축 레이블을 포함한 여러 시각화를 제공합니다. '
    '사인/코사인, 정규분포, 그룹별 박스플롯, 인터랙티브 산점도, FFT 신호 분석을 확인하세요.'
)
