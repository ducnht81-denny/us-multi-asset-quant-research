import streamlit as st

from src.config import (
    PROJECT_NAME,
    PROJECT_VERSION,
    RESEARCH_UNIVERSE,
    START_DATE,
)


def main():

    st.set_page_config(
        page_title=PROJECT_NAME,
        layout="wide",
    )

    st.title(PROJECT_NAME)

    st.caption(f"Version: {PROJECT_VERSION}")

    st.header("PHASE 01 - Project Foundation")

    st.success("Application initialized successfully.")

    st.metric(
        label="Research Universe",
        value=len(RESEARCH_UNIVERSE),
    )

    st.write("Research Start Date:", START_DATE)

    st.subheader("Research Assets")

    st.table([
        {
            "Asset": asset,
            "Symbol": symbol,
        }
        for asset, symbol in RESEARCH_UNIVERSE.items()
    ])

    st.info(
        "Foundation only. Market data has not been collected."
    )


if __name__ == "__main__":
    main()