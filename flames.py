import streamlit as st
s1=list(st.text_input("enter the name1"))
s2=list(st.text_input("enter the name2"))

for i in s1:
    if i in s2:
        s1.remove(i)
        s2.remove(i)
n=len(s1)+len(s2)
s="FLAMES"
while len(s)>1:
    i=n%len(s)-1
    if i==-1:
        s=s[:len(s)-1]
    else:
        s = s[i+1:] + s[:i] 
if st.button("Get results"):
    st.success(s)