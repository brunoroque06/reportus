from collections.abc import Callable

import streamlit as st

from src import ui


def page[T](
    title: str,
    key: str,
    inputs: Callable[[], T],
    results: Callable[[T], str],
    sessions: bool = True,
) -> None:
    ui.header(title)

    with ui.hori():
        with ui.vert():
            data = inputs()

        with ui.vert():
            n = ui.sessions(key) if sessions else 1
            slot = st.empty()
            report = results(data)
            if n > 1:
                report += "\n\n<multiple-sessions>"
            with slot:
                ui.text(report)
