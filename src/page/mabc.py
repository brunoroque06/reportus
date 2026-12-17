import datetime
from collections.abc import Callable

from src import ui
from src.page import template
from src.report import mabc
from src.report.mabc import Hand
from src.string import StrBuilder
from src.time import Delta


def display_age(a: Delta) -> ui.Color:
    if a.years < 7:
        return "red"
    if a.years < 11:
        return "green"
    return "blue"


Inputs = tuple[datetime.date, Delta, Hand, dict[str, int | None]]


def inputs() -> Inputs:
    asmt_date, _, age = ui.dates(5, 16, disp=display_age, key="mabc")

    comps = mabc.get_comps(age)
    comp_ids = list(comps.keys())

    with ui.hori():
        hand: Hand = ui.selectbox("Preferred Hand", ("Right", "Left"))
        failed = ui.multiselect("Failed", mabc.get_failed(), format_func=str.upper)

    raw: dict[str, int | None] = {}

    with ui.hori():
        for comp_id in comp_ids:
            with ui.vert():
                ui.markdown(f"**{comp_id}**")
                for exe in comps[comp_id]:
                    raw[exe] = ui.number_input(
                        label=exe.upper(),
                        min_value=0,
                        max_value=150,
                        step=1,
                        disabled=(exe in failed),
                    )

    for f in failed:
        raw[f] = None

    return asmt_date, age, hand, raw


def results(data: Inputs) -> StrBuilder:
    asmt_date, age, hand, raw = data
    comp, agg, rep = mabc.process(age, raw, asmt=asmt_date, hand=hand)

    with ui.hori():
        for c in ["hg", "bf", "bl"]:
            same_cat: Callable[[str], bool] = lambda i, pre=c: i.startswith(pre)
            t = comp.filter(id=same_cat)
            t = t.sort(key=lambda r: r.id if len(r.id) == 4 else r.id + "z")
            ui.table(t)

    ui.table(agg)
    return rep


def page():
    template.page("MABC", "mabc", inputs, results, name=True)
