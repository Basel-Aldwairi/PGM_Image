import streamlit as st
from streamlit import sidebar

from pgm_manager import *

st.set_page_config(
    page_title='PGM Viewer',
    layout='wide',
)

num_images = 2

if 'page' in st.session_state:
    st.session_state['page'] = 'PGM Viewer'

for i in range(num_images):

    if f'img{i}' not in st.session_state:
        st.session_state[f'img{i}'] = None
    if f'img_loaded{i}' not in st.session_state:
        st.session_state[f'img_loaded{i}'] = False

with sidebar:
    st.sidebar.header('PGM Options')

    page = st.radio('Pages : ', options=['PGM Viewer', 'PGM Convertor'])
    st.session_state['page'] = page

if st.session_state['page'] == 'PGM Viewer':

    st.title('PGM Viewer')

    img_cols = st.columns(num_images)

    text_cols = [0, 0, 0]
    load_button_col = [0, 0, 0]
    rm_button_col = [0, 0, 0]

    pgm_path = [0, 0, 0]
    load_button = [0, 0, 0]
    rm_button = [0, 0, 0]

    for i in range(num_images):

        with img_cols[i]:

            text_cols[i], load_button_col[i], rm_button_col[i] = st.columns(3)
            with text_cols[i]:
                pgm_path[i] = st.text_input(f'PGM path-{i}')

            with load_button_col[i]:
                load_button[i] = st.button(f'Load PGM-{i}')

            with rm_button_col[i]:
                rm_button[i] = st.button(f'Remove PGM-{i}')

            if rm_button[i]:
                st.session_state[f'img{i}'] = None
                st.session_state[f'img_loaded{i}'] = False

            if load_button[i] and pgm_path[i]:
                np_img = pgm_to_np(pgm_path[i])
                st.session_state[f'img{i}'] = np_img
                st.session_state[f'img_loaded{i}'] = True

            if st.session_state[f'img_loaded{i}']:
                st.image(st.session_state[f'img{i}'])


if st.session_state['page'] == 'PGM Convertor':
    st.title('PGM Convertor')

    cols = st.columns(2)
    with cols[0]:
        img_path = st.text_input('Image Path')
        destination_pgm_path = st.text_input('Destination PGM Path (with name)')
    with cols[1]:
        convert_button = st.button('Convert')

    if convert_button and img_path and destination_pgm_path:
        try:
            to_pgm(img_path, destination_pgm_path)
            st.success('PGM Converted Successfully')
        except Exception as e:
            st.error(e)


