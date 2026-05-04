import streamlit as st
st.title("Kalkulator percobaan ginting")

# '%.OF'
# 'format'
saldo_input= st.text_input("isi saldo kamu:",value=10000)
tarik_input = st.text_input("mau tarik berapa?:",value=0)

saldo = int(saldo_input.replace(".", "").replace(",", ""))
tarik = int(tarik_input.replace(".", "").replace(",", ""))
hasil = saldo - tarik 

if st.button("cek hasil"):
    if hasil >=30000 :
       st.success(f"saldo aman kok lek:, Rp{hasil:,}")
    elif hasil >=10000 :
       st.warning(f"duh saldo kau sisa dikit:, Rp{hasil:,}")
    else:
       st.error(f"abis saldo kau")
