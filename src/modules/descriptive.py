import streamlit as st
from src.math_engine.central import mean, median, mode
from src.math_engine.dispersion import (
    data_range, variance, std_dev, mad, quartiles, iqr, percentile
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
    st.title("Descriptive Statistics")
    st.caption("All calculations are hand-coded from scratch — no NumPy or Pandas.")

    raw = st.text_area(
        "Enter your dataset",
        placeholder="e.g.  4, 8, 15, 16, 23, 42",
        height=80,
    )

    if not raw.strip():
        st.info("Paste or type numbers above (comma- or space-separated) to begin.")
        return

    data = _parse_input(raw)
    if data is None:
        st.error("Could not parse input — make sure all values are numbers.")
        return
    if len(data) < 2:
        st.warning("Enter at least 2 values to compute dispersion metrics.")
        return

    n = len(data)
    mu = mean(data)
    med = median(data)
    mo = mode(data)
    rng = data_range(data)
    s2 = variance(data, sample=True)
    sigma2 = variance(data, sample=False)
    s = std_dev(data, sample=True)
    sigma = std_dev(data, sample=False)
    m_mad = mad(data)
    q = quartiles(data)
    interquartile = iqr(data)

    # --- Central Tendency ---
    st.subheader("Measures of Central Tendency")
    c1, c2, c3 = st.columns(3)
    c1.metric("Mean (x̄)", f"{mu:.4f}")
    c2.metric("Median", f"{med:.4f}")
    if isinstance(mo, str):
        c3.metric("Mode", mo)
    else:
        c3.metric("Mode", ", ".join(str(v) for v in mo))

    # --- Dispersion ---
    st.subheader("Measures of Dispersion")
    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Range", f"{rng:.4f}")
    d2.metric("Sample Variance (s²)", f"{s2:.4f}")
    d3.metric("Sample Std Dev (s)", f"{s:.4f}")
    d4.metric("MAD", f"{m_mad:.4f}")

    with st.expander("Population equivalents (σ², σ)"):
        p1, p2 = st.columns(2)
        p1.metric("Population Variance (σ²)", f"{sigma2:.4f}")
        p2.metric("Population Std Dev (σ)", f"{sigma:.4f}")

    # --- Quartiles & Percentiles ---
    st.subheader("Quartiles & Distribution")
    q1c, q2c, q3c, iqrc = st.columns(4)
    q1c.metric("Q1 (25th pct)", f"{q['Q1']:.4f}")
    q2c.metric("Q2 / Median", f"{q['Q2']:.4f}")
    q3c.metric("Q3 (75th pct)", f"{q['Q3']:.4f}")
    iqrc.metric("IQR", f"{interquartile:.4f}")

    with st.expander("Custom percentile lookup"):
        p_val = st.slider("Percentile", 0, 100, 50)
        st.metric(f"P{p_val}", f"{percentile(data, p_val):.4f}")

    # --- Frequency chart ---
    st.subheader("Frequency Distribution")
    freq: dict = {}
    for x in sorted(data):
        key = str(int(x)) if x == int(x) else str(x)
        freq[key] = freq.get(key, 0) + 1
    st.bar_chart(freq)

    with st.expander("Raw sorted dataset"):
        st.write(sorted(data))
