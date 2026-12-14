import datetime
from collections.abc import Callable, Sequence
from functools import partial
from typing import Any, Literal

import streamlit as st

from src.table import Table
from src.time import Delta, minus_delta, to_delta, today

date_input = partial(st.date_input, format="DD.MM.YYYY", width=120)
markdown = partial(st.markdown)
multiselect = partial(st.multiselect, width=380)
number_input = partial(st.number_input, width=140)
text_input = partial(st.text_input)


def header(title: str):
    st.subheader(title)


def selectbox[T](label: str, opts: Sequence[T], **kwargs: Any) -> T:
    return st.selectbox(label, opts, width=120, **kwargs)


def hori():
    return st.container(horizontal=True, width="content")


def vert():
    return st.container(
        horizontal=False,
        horizontal_alignment="center",
        width="content",
    )


Color = Literal["blue", "green", "red"]


def dates(
    min_years: int,
    max_years: int,
    key: str,
    disp: Callable[[Delta], Color] = lambda _: "blue",
) -> tuple[datetime.date, datetime.date, Delta]:
    date = today()
    with hori():
        asmt = date_input("Assessment", date, key=f"{key}_asmt", max_value=date)
        birth = date_input(
            "Birthday",
            minus_delta(
                asmt, Delta(years=min_years + int((max_years - min_years) / 2))
            ),
            key=f"{key}_birth",
            max_value=minus_delta(asmt, Delta(min_years)),
            min_value=minus_delta(asmt, Delta(years=max_years - 1, days=364)),
        )

    age = to_delta(birth, asmt)
    age_disp = f"{age.years} years {age.months} months {age.days} days"
    color = disp(age)
    st.badge(age_disp, color=color, icon=":material/cake:")

    return asmt, birth, age


def sessions(key: str) -> int:
    return number_input(
        "Sessions",
        min_value=1,
        max_value=16,
        value=1,
        step=1,
        key=f"{key}_sessions",
    )


def table(
    table: Table[Any],
    hide_cols: list[str] | None = None,
    level: Literal["arrow", "none", "zero"] = "arrow",
):
    if hide_cols is None:
        hide_cols = []

    dicts = table.to_dicts()

    def map_level(l: str) -> str:
        if level == "arrow":
            return {"0": "↑", "1": "→"}.get(l, "↓")
        elif level == "none":
            return {}.get(l, "●")
        return {"0": "↑", "1": "Ø"}.get(l, "↓")

    st.dataframe(
        dicts,
        column_config={
            "level": st.column_config.MultiselectColumn(
                "",
                options=[
                    "0",
                    "1",
                    "2",
                    "3",
                ],
                color=["green", "yellow", "red", "red"],
                disabled=True,
                format_func=map_level,
            ),
            "percentile": st.column_config.ProgressColumn(
                format="%.1f %%", label="%", max_value=100
            ),
            **{c: None for c in hide_cols},
        },
        hide_index=True,
        width="content",
    )


def text(txt: str):
    st.code(txt, language=None, wrap_lines=True, width="content")


cache = st.cache_data
