from collections.abc import Callable

import streamlit as st

from src import ui
from src.string import StrBuilder


def page[T](
    title: str,
    key: str,
    inputs: Callable[[], T],
    results: Callable[[T], StrBuilder],
    sessions: bool = True,
    name: bool = False,
) -> None:
    ui.header(title)

    with ui.hori():
        with ui.vert():
            data = inputs()

        with ui.vert():
            with ui.hori():
                nm = ui.text_input("Name", key=f"{key}_name") if name else None
                n = ui.sessions(key) if sessions else 1
            slot = st.empty()
            report = results(data)
            if n > 1:
                report.add()
                report.add(
                    f"Der Test wurde aus Motivationsgründen in {n} Sitzungen durchgeführt, was nicht der standardisierten Durchführung entspricht und auf einen erhöhten Zeitbedarf im Schulalltag hindeuten könnte."
                )
            with slot:
                ui.text(report.build(nm or "<Name>"))
