import streamlit as st

st.title("Umair Ahmed")

best_mobile = st.selectbox("Select you Mobile", ["select you mobile",'SAMSUNG','OPPO', 'Iphone'])

if best_mobile != "select you mobile":
    st.success(f"you have won {best_mobile} mobile")

is_clicked = st.button("Click me")
if is_clicked:
    st.success("You clicked the button")


st.subheader("checkbox")
is_checkbox = st.checkbox("time is 9 - 5")
# st.write(is_checkbox)
if is_checkbox:
    st.write(is_checkbox)


st.subheader("Raddio Buttons")
selected = st.radio("Select your section", ["A","B","C"])

if selected == "A":
    st.success("Teaher of Sectin A is MR: Nabeel")
elif selected == "B":
    st.success("Teaher of Sectin b is MR: Umair")
else:
    st.success("Teaher of Sectin C is MR: Huzaifa")

st.subheader("Slider")

slider = st.slider("Select you range in $ ", 10,10000,50)
st.write(slider)


number = st.number_input("select you item numbers", min_value=1, max_value=10, step=2)
st.write(number)


name = st.text_input("What is your name")
if name:
    st.subheader(f"Hello Mr: {name}")



