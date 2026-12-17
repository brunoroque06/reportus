import datetime
import typing

from src import ui
from src.page import template
from src.report import dtvp, dtvpa
from src.string import StrBuilder
from src.time import Delta

Inputs = tuple[datetime.date, Delta, dict[str, int]]


def page(rep: typing.Literal["dtvp3", "dtvpa"]) -> None:
    if rep == "dtvp3":
        title = "DTVP-3"
        min_age = 4
        max_age = 13
        get_tests = dtvp.get_tests
        process = dtvp.process
    else:
        title = "DTVP-A"
        min_age = 11
        max_age = 18
        get_tests = dtvpa.get_tests
        process = dtvpa.process

    def inputs() -> Inputs:
        asmt_date, _, age = ui.dates(min_age, max_age, key=rep)

        raw: dict[str, int] = {}
        for k, v in get_tests().items():
            raw[k] = ui.number_input(v, step=1)

        return asmt_date, age, raw

    def results(data: Inputs) -> StrBuilder:
        asmt_date, age, raw = data
        sub, comp, report = process(age, raw, asmt_date)
        lvl = "zero"
        ui.table(sub, hide_cols=["id"], level=lvl)
        ui.table(comp, level=lvl)
        return report

    template.page(title, rep, inputs, results)
