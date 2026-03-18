import streamlit as st

st.set_page_config(page_title='자기소개', layout='centered')

st.title('안녕하세요! 자기소개 페이지입니다')

st.header('1. 기본 정보')
st.markdown('''
- 이름: 홍길동 (예시)
- 직무: 데이터 분석가 / ML 엔지니어
- 관심 분야: 데이터 시각화, 머신러닝, 자연어처리
- 언어: Python, SQL, R (선택)
''')

st.header('2. 강점 / 경험')
st.write('''
- 복잡한 데이터를 이해하기 쉬운 인사이트로 변환하는 능력
- Pandas / NumPy / Matplotlib / Seaborn / Plotly 기반 분석 경험
- 프로젝트 형태로 ETL, 모델링, 결과 대시보드 제작 경험
- 협업을 통한 문제 해결과 코드 리뷰 능숙
''')

st.header('3. 기술 스택')
st.markdown('''
- Python, Jupyter, Streamlit
- Pandas, NumPy, SciPy
- Scikit-learn, TensorFlow, PyTorch
- SQL, NoSQL, Git
''')

st.header('4. 목표')
st.write('데이터 기반 의사결정을 돕고, 사용자에게 쉽게 전달되는 분석 제품을 만드는 것이 목표입니다.')

st.header('5. 연락')
st.markdown('- 이메일: example@example.com\n- 깃허브: https://github.com/example\n- 블로그: https://blog.example.com')
