import streamlit as st

st.title("Ev Kira ama Semt Bizim")
st.balloons()

brut= st.number_input ("Brüt Gelirinizi Giriniz" )
is_ucret=st.checkbox("Ücret Geliri mi? ")

v190=190000*0.15
v400=210000*0.20
v1500=1100000*0.27
v1000=600000*0.27
v5300=3800000*0.35
v5300ud=4300000*0.35

if is_ucret:
    if brut<190000:
        vergi=brut*0.15
    elif brut<400000:
        vergi=v190+((brut-190000)*0.20)
    elif brut<1500000:
        vergi=v190+v400+((brut-400000)*0.27)
    elif brut<5300000:
        vergi=v190+v400+v1500+((brut-1_500_000)*0.35)
    else:
        vergi=v190+v400+v1500+v5300+((brut-5300000)*0.40)
else:
    if brut<190000:
        vergi=brut*0.15
    elif brut<400000:
        vergi=v190+((brut-190000)*0.20)
    elif brut<1000000:
        vergi=v190+v400+((brut-400000)*0.27)
    elif brut<5300000:
        vergi=v190+v400+v1000+((brut-1000000)*0.35)
    else:
        vergi=v190+v400+v1000+v5300ud+((brut-5300000)*0.40)


net=brut-vergi
ayliknet=net/12

st.write("Brüt:",brut,"Net:",net,"Aylık Net:",ayliknet,"Aylık Brüt:",brut/12,"Vergi",vergi)
