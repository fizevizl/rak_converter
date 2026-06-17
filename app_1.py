import streamlit as st
import pandas as pd
import subprocess
import os
import urllib.request
import tarfile
import platform
import json
import warnings
from pathlib import Path
from datetime import datetime
from bs4 import XMLParsedAsHTMLWarning

warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

st.set_page_config(page_title='Rak converter', page_icon='🦞')

st.title("🦞 Rak converter")
st.info("Nahrát pouze soubor XML")

uploaded_file = st.file_uploader("XML file", type=["xml"])