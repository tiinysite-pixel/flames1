
import streamlit as st
st.header("Welcome to FLAMES World .!.!.!")
a=list(st.text_input("enter a name : ").lower().replace(" ",""))
b=list(st.text_input("enter another name :").lower().replace(" ",""))

if st.button("submit"):
    if a==b:
        st.error("Enter different names ...")
    elif not a or not b:
        st.error("enter the names...")
    else:
        for i in a[:]:
            if i in b:
                a.remove(i)
                b.remove(i)
        size=len(a)+len(b)
        s="flames"
        while len(s)>1:
            idx=(size%len(s))-1
            if idx>=0:
                s=s[idx+1:]+s[:idx]
            else:
                s=s[:-1]
        realtion={'f':'friends','l':'lovers','a':'affectionate','m':'marriage','e':'enemis','s':'sister'}
        st.success(f"Relation is {realtion[s]}")