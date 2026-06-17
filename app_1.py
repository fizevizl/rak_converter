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


def try_read_xml(file) -> pd.DataFrame:
    try:
        file.seek(0)
        root = ET.parse(file).getroot()
        items = root.findall(".//Id")
        if items:
            all_keys = []
            for item in items:
                for child in item:
                    if child.tag not in all_keys:
                        all_keys.append(child.tag)
            rows = [{child.tag: child.text for child in item} for item in items]
            return pd.DataFrame(rows, columns=all_keys)
    except Exception:
        pass
    raise ValueError("The file format was not recognized. Please ensure it is a valid XML file.")


warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

st.set_page_config(page_title="Rak converter", page_icon="🦞")
st.title("🦞 RAK DB converter")
st.info("Nahrát pouze soubor XML")
uploaded_file = st.file_uploader("XML file", type=["xml"])


if uploaded_file:
    try:
        df = try_read_xml(uploaded_file)

        if df.empty:
            st.warning("No data found.")
            st.stop()

        st.dataframe(df, use_container_width=True)

        buf = BytesIO()
        df.to_excel(buf, index=False)
        buf.seek(0)

        out_name = uploaded_file.name.rsplit(".", 1)[0] + ".xlsx"
        st.download_button(
            label="⬇️ Download XLSX",
            data=buf,
            file_name=out_name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

    except Exception as e:
        st.error(f"Error: {e}")