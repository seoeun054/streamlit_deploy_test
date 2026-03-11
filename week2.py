# import streamlit as st
# st.title('안녕~~')
# st.header('한양여자대학교')
# st.subheader('빅데이터과 학생 여러분~~')

# st.write('# 안녕')
# st.write('## 한양여자대학교')
# st.write('### 빅데이터과')
# st.write('**학생여러분**')

# st.write('''
# |이름|소속|전화번호|
# |---|---|---|
# |하효동|한양여대|010-1111-1111|
# |한양이|한양여대|010-2222-2222|
# ''')

# text = st.text_input('입력: ',
#                      width=200)
# st.write(text)

# col1, col2, col3 = st.columns([1,3,1])
# with col1:
#     st.write('왼쪽 열')
# with col2:
#     st.write('중간 -넓은 열')
# with col3:
#     st.write('오른쪽 열')

# with st.sidebar:
#     st.write('사이드 바')
#     st.write('사이드 바에 표시할 텍스트')

# st.set_page_config(
#     page_title= '한양여자대학교 빅데이터과',
#     page_icon = '❤️',
#     layout = 'wide'
# )
# st.write('안녕하세요.')

# import streamlit as st
# button = st.button('클릭하세요.')
# if button:
#     st.write('버튼을 클릭한 경우에만 출력하는 내용')

# import streamlit as st
# st.link_button('네이버로 가기','https://naver.com')

# import streamlit as st
# user_text = st.text_input('무슨 과일을 좋아하세요?')
# if user_text:
#     st.write(f'당신은 {user_text}를 좋아하는군요.')

# import streamlit as st
# user_text = st.chat_input('무슨 과일을 좋아하세요?')
# if user_text:
#     st.write(f'당신은 {user_text}를 좋아하는군요.')

# import streamlit as st
# option = st.selectbox('좋아하는 과일을 선택하세요.',['사과','바나나','체리'])
# st.write(f'선택한 과일: {option}')

# import streamlit as st
# option = st.multiselect('좋아하는 과일을 선택하세요.',['사과','바나나','체리'])
# st.write(f'선택한 과일들: {option}')

# import streamlit as st
# uploaded_file = st.file_uploader('파일을 업로드하세요.')
# if uploaded_file:
#     st.write(uploaded_file.name)
#     file_content = uploaded_file.read().decode('utf-8')
#     st.write(file_content)

# import streamlit as st
# data = '''여러 줄의 예제 텍스트를 작성해 다운로드 기능을 테스트합니다.
# 이 텍스트는 Streamlit에서 다운로드 버튼을 누르면 저장됩니다.
# 예제 텍스트를 다운로드해 기능을 확인해보세요.
# '''
# download_button = st.download_button(
#     '텍스트 다운로드',
#     data=data,
#     file_name='결과.txt'
# )

# import streamlit as st
# counter = 0
# button = st.button('카운터 증가')
# if button:
#     counter+=1
# st.write(counter)

# import streamlit as st
# if 'counter' not in st.session_state:
#     st.session_state.counter=0
# button = st.button('카운터 증가')
# if button:
#     st.session_state.counter+=1
# st.write(st.session_state.counter)



import streamlit as st

if 'counter1' not in st.session_state:
    st.session_state.counter1=0
if 'counter2' not in st.session_state:
    st.session_state.counter2=0
if 'counter3' not in st.session_state:
    st.session_state.counter3=0
button1 = st.button('카운터1: 1부터 시작해서 1씩 증가')
button2 = st.button('카운터2: 2부터 시작해서 2씩 증가')
button3 = st.button('카운터3: 3부터 시작해서 3씩 증가')
if button1:
    st.session_state.counter1+=1
if button2:
    st.session_state.counter2+=2
if button3:
    st.session_state.counter3+=3
st.write(f'카운터1: {st.session_state.counter1}')
st.write(f'카운터2: {st.session_state.counter2}')
st.write(f'카운터3: {st.session_state.counter3}')