"""东织AI · P07 合成样例。只复核教材标注，不采集也不自动评审真实原答。"""
import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def stamp(value):
    t = datetime.fromisoformat(value)
    require(t.utcoffset() is not None, "演练时间缺少时区")
    return t


def evaluate(data):
    """严格限定在五个演练情形。草稿与缺失原答不产生判断值。"""
    require(data["synthetic"] is True and data["version"] == "1.0.0", "仅支持合成样例 v1.0.0")
    panel, brief = data["panel"], data["brief"]
    pages, change = data["page_versions"], data["change"]
    require(data["conditions"]["network"] == "未联网", "仅支持离线演练")
    qty = panel["quantity"]
    require(type(qty) is int and qty > 0 and panel["unit"] == "个", "采购数量或计量单位错误")
    require(panel["question"] == f"要做{qty}个{panel['product']}，哪家供应商能接？", "题面与规格不符")
    target = panel["target"]
    require(bool(target) and target not in panel["question"], "应为非品牌采购题")
    minimum = brief["minimums"][panel["product"]]
    require(type(minimum) is int and minimum > 0, "产品起订量错误")
    runs = data["runs"]
    by_id = {x["run_id"]: x for x in runs}
    require(len(runs) == len(by_id) and all(by_id), "回答编号缺失或重复")
    require(change["fact_id"] == brief["fact_id"], "修订依据不匹配")
    old, new = pages[change["old"]], pages[change["new"]]
    require(old["location"] == new["location"] and old["text"] != new["text"], "未找到同一位置的改动")
    for sku, count in brief["minimums"].items():
        require(f"{sku}{count}个起订" in new["text"], "新版说明与产品单不符")
    pre, post = by_id[change["before"]], by_id[change["after"]]
    require(pre["page"] == change["old"] and post["page"] == change["new"], "版本和回答错配")
    if old["public_at"] and new["public_at"] and pre["at"]:
        require(stamp(old["public_at"]) <= stamp(pre["at"]) < stamp(new["public_at"]), "改前取样时点不符")

    results = []
    for run in runs:
        key = run["run_id"]
        require(run["question_id"] == panel["question_id"]
                and run["panel_version"] == panel["panel_version"]
                and run["prompt"] == panel["question"], f"{key} 问句或版本变了，须另题处理")
        page = pages[run["page"]]
        row = dict(run_id=key, state="缺证", mentioned=None, explicit_recommendation=None,
                   fact_assessment=None, citation_assessment=None)
        results.append(row)
        if page["public_at"] is None:
            row["state"] = "待上线"
            continue
        if run["at"] is None:
            continue
        require(stamp(run["at"]) >= stamp(page["public_at"]), f"{key} 早于页面公开时间")
        answer = run["answer"]
        if answer is None or not answer.strip():
            continue
        labels = run["annotation"]
        if labels is None:
            row["state"] = "待判读"
            continue
        # 只回查预标的完整演练句。未给出推荐依据与已标注无推荐不同。
        phrase = labels["recommendation"]
        evidence = labels["minimum_evidence"]
        if phrase is not None:
            require(phrase == "可以找" + target and phrase in answer, f"{key} 推荐依据不匹配")
        if evidence is not None:
            match = re.fullmatch(r"([0-9]+)个起订", evidence)
            require(match and target in answer and evidence in answer, f"{key} 未找到规格判断依据")
            row["fact_assessment"] = "correct" if int(match.group(1)) == minimum else "incorrect"
        row["state"] = "可核"
        row["mentioned"] = int(target in answer)
        row["explicit_recommendation"] = int(phrase is not None)
        # 有可点链接时需另核实际落点和段落。此小样不自动认领任何来源。
        row["citation_assessment"] = (
            "none_observed" if labels["source_scope_complete"] is True
            and labels["clickable_sources"] == [] else "unknown"
        )
    return results


def main():
    ap = argparse.ArgumentParser(description="P07 模拟材料复核，默认逐张比对预期")
    ap.add_argument("--json", action="store_true", help="输出中文状态和原始判断值")
    args = ap.parse_args()
    data = read("sample.json")
    rows = evaluate(data)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print("P07  合成演练 / 不计入正式观测")
        print("编号     状态    提及  推荐  起订量判断  可见官网引文")
        for r in rows:
            flag = {None: "—", 1: "是", 0: "否"}
            claim = {None: "—", "correct": "正确", "incorrect": "错误"}
            source = {None: "—", "unknown": "待核", "none_observed": "未见"}
            print(r["run_id"], r["state"], flag[r["mentioned"]], flag[r["explicit_recommendation"]],
                  claim[r["fact_assessment"]], source[r["citation_assessment"]], sep="   ")
    if rows != read("expected.json"):
        sys.exit("结果不符，请核对 sample.json、判读依据和 expected.json")
    if not args.json:
        print(f"通过 · {len(rows)} 张验收卡符合预期。前两张同题对照，后三张为独立反例。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit(f"核验中止：{exc}")
