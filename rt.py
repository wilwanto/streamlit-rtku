import streamlit as st
import pandas as pd
import os

# Set up the title
#st.title("PEMILIHAN KETUA RUKUN TETANGGA (RT)")
st.title("PEMILIHAN KETUA RUKUN TETANGGA (RT)")
# Personal Information section
st.header("SIRNAGALIH RT.01 RW.01 MEGAMENDUNG")

# Text input for name
name = st.text_input("Nama ")
hp = st.text_input("Nomor HP ")

# Number input for age
#age = st.slider("How old are you?", 0, 100, 25)

# Multiple choice question using radio buttons
st.header("PILIHAN ANDA")

pilihketua = st.radio(
    "PILIH KETUA RT",
    ["SULE", "BOLOT", "KOMENG", "PARTO"],
    captions=[
        "Membangun lebih maju",
        "Bersama kita membangun",
        "Lingkungan bersama kita maju",
        "Diatas rata rata maju bersama"
    ]
)

pilihwakil = st.radio(
    "PILIH WAKIL KETUA RT",
    ["CUT TARI","AMANDA MANOPO","LUNA MAYA"],
    captions=[
        "Aku melu wae",
        "Sing penting tresnoku",
        "Alon alon asal kelakon"
    ]
)

# Submit button
if st.button("Submit Questionnaire"):
    # Display results
    
    data = {'Nama': [name], 'Nomro HP':[hp], 'Pilihan Anda':[pilihketua]}
    data2 = {'Nama': [name], 'Nomro HP':[hp], 'Pilihan Anda':[pilihwakil]}
    df=pd.DataFrame(data)
    df2=pd.DataFrame(data2)

    # Check if the CSV file already exists
    file_exists = os.path.isfile('RT.csv')

    # Save the data to a CSV file
    df.to_csv('RT.csv', mode='a', header=not file_exists, index=False)
    df2.to_csv('RT.csv', mode='a', header=not file_exists, index=False)
    st.write("Anda telah memilih :", pilihketua  , "SEBAGAI KETUA RT, DAN", pilihwakil  , "SEBAGAI WAKIL KETUA RT")
    
    st.success('Jawaban Anda berhasil disimpan!')
    st.header("Terimaksih Anda Telah Berpartisipasi Dalam Memilih")
    
  
# Display saved responses
#if os.path.isfile('RT.csv'):
#    saved_data = pd.read_csv('RT.csv')
#    st.subheader('Saved Responses')
#    st.dataframe(saved_data)
