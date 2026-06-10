import streamlit as st
from src.math_engine.central import mean, median, mode
from src.math_engine.dispersion import (
    data_range, variance, std_dev, mad, quartiles, iqr
)


def _parse_input(raw: str) -> list[float] | None:
    raw = raw.replace(",", " ")
    tokens = raw.split()
    if not tokens:
        return None
    try:
        return [float(t) for t in tokens]
    except ValueError:
        return None


def show():
    st.title("Quick Analysis")
    st.caption("Instant data summary and outlier detection using the IQR method.")

    raw = st.text_area(
        "Enter your dataset",
        placeholder="e.g.  2, 5, 7, 8, 9, 10, 11, 50",
        height=80,
        key="analysis_input",
    )

    if not raw.strip():
        st.info("Paste or type numbers above (comma- or space-separated) to begin.")
        return

    data = _parse_input(raw)
    if data is None:
        st.error("Could not parse input — make sure all values are numbers.")
        return
    if len(data) < 2:
        st.warning("Enter at least 2 values.")
        return

    n = len(data)

    # --- Data Summary ---
    st.subheader("Data Summary")
    s1, s2, s3, s4 = st.columns(4)
    s1.metric("Count (n)", n)
    s2.metric("Min", f"{min(data):.4g}")
    s3.metric("Max", f"{max(data):.4g}")
    s4.metric("Range", f"{data_range(data):.4g}")

    s5, s6, s7, s8 = st.columns(4)
    s5.metric("Mean", f"{mean(data):.4g}")
    s6.metric("Median", f"{median(data):.4g}")
    s7.metric("Std Dev (s)", f"{std_dev(data):.4g}")
    s8.metric("MAD", f"{mad(data):.4g}")

    q = quartiles(data)
    t1, t2, t3, t4 = st.columns(4)
    t1.metric("Q1", f"{q['Q1']:.4g}")
    t2.metric("Q2", f"{q['Q2']:.4g}")
    t3.metric("Q3", f"{q['Q3']:.4g}")
    t4.metric("IQR", f"{iqr(data):.4g}")

    mo = mode(data)
    if isinstance(mo, str):
        st.info(f"Mode: {mo}")
    else:
        st.info(f"Mode: {', '.join(str(v) for v in mo)}")

    # --- Outlier Detection ---
    st.subheader("Outlier Detection (IQR Method)")

    interquartile = iqr(data)
    lower_fence = q["Q1"] - 1.5 * interquartile
    upper_fence = q["Q3"] + 1.5 * interquartile

    outliers = [x for x in data if x < lower_fence or x > upper_fence]
    clean = [x for x in data if lower_fence <= x <= upper_fence]

    f1, f2 = st.columns(2)
    f1.metric("Lower Fence  (Q1 − 1.5·IQR)", f"{lower_fence:.4g}")
    f2.metric("Upper Fence  (Q3 + 1.5·IQR)", f"{upper_fence:.4g}")

    if outliers:
        st.error(f"Outliers detected: **{sorted(outliers)}**")
    else:
        st.success("No outliers detected in this dataset.")

    with st.expander("Annotated value list"):
        rows = []
        for x in sorted(data):
            tag = "🔴 OUTLIER" if x in outliers else "✅ Normal"
            rows.append({"Value": x, "Status": tag})
        st.table(rows)

    if outliers:
        st.subheader("Summary Without Outliers")
        if len(clean) >= 2:
            c1, c2, c3 = st.columns(3)
            c1.metric("Trimmed Mean", f"{mean(clean):.4g}")
            c2.metric("Trimmed Std Dev", f"{std_dev(clean):.4g}")
            c3.metric("Count", len(clean))
        else:
            st.warning("Too few values remain after removing outliers to compute stats.")
