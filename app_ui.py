import streamlit as st
import app_db
import app_api

st.title('First Solution In ProjectBased Course')

option=st.sidebar.selectbox('Select your option',('MOVIES API CALL BY ID','MOVIES API CALL BY NAME',
                                                  'SELECT ALL RECORDS','INSERT RECORDS'))

if option =='MOVIES API CALL BY ID':
    id_movie=st.text_input('Enter movie id')
    if st.button('Show Data'):
            result=app_api.get_movie_by_id(id_movie)
            if result=="ERROR" or result[3]==None:
                st.error('Your ID IS WRONG')
            else:
                 st.write(result)



elif option=="MOVIES API CALL BY NAME" :
    pass

elif option=="SELECT ALL RECORDS" :
    if st.button('Show Data'):
         result=app_db.select_all_record()
         if len(result)>0:
                st.write(result)
         else:
                st.warning('Table Is Empty')

elif option=="INSERT RECORDS" :
    pass