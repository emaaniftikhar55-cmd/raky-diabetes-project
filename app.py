import streamlit as st
import pickle
import numpy as np

with open("knnmodel.pkl", "rb") as f:
    model = pickle.load(f)



