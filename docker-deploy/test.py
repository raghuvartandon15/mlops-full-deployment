import pickle
import streamlit as st

st.title("my ml app")

def get_input():
    pclass = st.selectbox("Passenger Class",[1, 2, 3],key="pclass")

    sex = st.radio(label="choose the gender of the person",options=["male", "female"],key="sex")

    age = st.number_input(label="enter age of person:",key="age")

    fare = st.number_input(label="enter the ticket fare:",key="fare")

    familysize = st.number_input(label="enter the family size:",min_value=1,key="familysize")
    isAone = 0
    return pclass, sex, age, fare, familysize, isAone

def preprocess_input(sex, familysize, isAlone):
    if sex=='male':
        sex_encoded=0
    else:
        sex_encoded=1
    if familysize<=1: isAlone=1 
    else: isAlone=0
    return sex_encoded, familysize, isAlone

def model_infrence(pclass, sex_encoded, age, fare, familysize, isAlone):
    with open("ml_pipiline.pkl", "rb") as file:
        loaded_model_pipeline=pickle.load(file)

    prediction=loaded_model_pipeline.predict([[pclass, sex_encoded, age, fare, familysize, isAlone]])
    return prediction

def click_button(prediction):
    if st.button("predict"):
        if prediction[0]==0: st.error("you are dead")
        else: st.success("you survived congrats")


def main():
    pclass, sex, age, fare, familysize, isAlone=get_input()
    sex_encoded, familysize, isAlone=preprocess_input(sex, familysize, isAlone)
    prediction=model_infrence(pclass, sex_encoded, age, fare, familysize, isAlone)
    click_button(prediction)


if __name__=="__main__":
    main()