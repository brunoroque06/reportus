import datetime
from collections.abc import Callable

from src import ui
from src.page import template
from src.report import spm
from src.report.spm import Filer, Form, Version
from src.time import today

Inputs = tuple[datetime.date, Form, Version, Filer, str | None, dict[str, int]]


def inputs() -> Inputs:
    date = today()

    def ver1():
        return ver == 1

    with ui.hori():
        ver: Version = ui.selectbox("Version", (1, 2))
        asmt = ui.date_input("Assessment", date, key="spm", max_value=date)
    with ui.hori():
        form = ui.selectbox("Form", spm.forms(ver))
        filer_fmt: Callable[[Filer], str] = lambda f: f.name
        filer = ui.selectbox(
            "Filled by",
            spm.filers(form),
            format_func=filer_fmt,
        )

    scores = spm.get_scores()

    left_forms = (
        ["soc", "vis", "hea"] if ver1() else ["vis", "hea", "tou", "t&s", "bod", "bal"]
    )
    right_forms = ["tou", "t&s", "bod", "bal", "pln"] if ver1() else ["pln", "soc"]

    raw: dict[str, int] = {}

    with ui.hori():
        with ui.vert():
            for s in left_forms:
                raw[s] = ui.number_input(scores[s], step=1)

        with ui.vert():
            for s in right_forms:
                raw[s] = ui.number_input(scores[s], step=1)

    name = None
    if not ver1():
        name = ui.text_input("Name")

    return asmt, form, ver, filer, name, raw


def results(data: Inputs) -> str:
    res, rep = spm.process(*data)
    ui.table(res, level="none")
    return rep


def page():
    template.page("SPM", "spm", inputs, results, sessions=False)
