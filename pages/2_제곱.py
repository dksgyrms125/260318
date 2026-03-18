import streamlit as st

st.set_page_config(page_title='제곱 클릭 버튼', layout='centered')

st.title('클릭할 때마다 숫자 제곱하기')

초기값 = st.number_input('초기 숫자를 입력하세요', min_value=0.0, value=2.0, step=1.0)

if 'value' not in st.session_state:
    st.session_state.value = 초기값

def set_initial_value():
    st.session_state.value = 초기값

def square_value():
    st.session_state.value = st.session_state.value ** 2

st.button('초기값 반영', on_click=set_initial_value)

st.write('현재 값:', st.session_state.value)

st.button('제곱하기', on_click=square_value)

st.write('''
- 초기값 입력 후 `초기값 반영` 버튼을 눌러 시작하세요
- `제곱하기` 버튼을 누를 때마다 값이 제곱됩니다
''')
