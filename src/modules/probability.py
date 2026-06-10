import streamlit as st
from src.math_engine.probability import (
    binomial_pmf, binomial_cdf,
    poisson_pmf, poisson_cdf,
    z_score, normal_pdf, normal_cdf,
)


def show():
    st.title("Probability & Distributions")
    st.caption("Manual implementations of Binomial, Poisson, and Normal distributions.")

    tab1, tab2, tab3 = st.tabs(["Binomial", "Poisson", "Normal / Z-Score"])

    # ── Binomial ──────────────────────────────────────────────────────────────
    with tab1:
        st.subheader("Binomial Distribution  X ~ B(n, p)")
        st.latex(r"P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}")

        col1, col2, col3 = st.columns(3)
        n = col1.number_input("Trials (n)", min_value=1, max_value=200, value=10, step=1)
        k = col2.number_input("Successes (k)", min_value=0, max_value=int(n), value=3, step=1)
        p = col3.slider("Probability (p)", 0.0, 1.0, 0.5, 0.01)

        k = min(int(k), int(n))
        pmf_val = binomial_pmf(int(n), k, p)
        cdf_val = binomial_cdf(int(n), k, p)

        r1, r2 = st.columns(2)
        r1.metric("P(X = k)", f"{pmf_val:.6f}")
        r2.metric("P(X ≤ k)", f"{cdf_val:.6f}")

        with st.expander("Full PMF table"):
            rows = [{"k": i, "P(X = k)": f"{binomial_pmf(int(n), i, p):.6f}",
                     "P(X ≤ k)": f"{binomial_cdf(int(n), i, p):.6f}"}
                    for i in range(int(n) + 1)]
            st.table(rows)

        chart_data = {str(i): binomial_pmf(int(n), i, p) for i in range(int(n) + 1)}
        st.bar_chart(chart_data)

    # ── Poisson ───────────────────────────────────────────────────────────────
    with tab2:
        st.subheader("Poisson Distribution  X ~ Pois(λ)")
        st.latex(r"P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}")

        col1, col2 = st.columns(2)
        lam = col1.number_input("Rate (λ)", min_value=0.1, max_value=50.0, value=3.0, step=0.1)
        k_p = col2.number_input("Events (k)", min_value=0, max_value=100, value=2, step=1)

        pmf_p = poisson_pmf(int(k_p), lam)
        cdf_p = poisson_cdf(int(k_p), lam)

        r1, r2 = st.columns(2)
        r1.metric("P(X = k)", f"{pmf_p:.6f}")
        r2.metric("P(X ≤ k)", f"{cdf_p:.6f}")

        display_max = min(int(lam * 3) + 1, 40)
        with st.expander("Full PMF table"):
            rows = [{"k": i, "P(X = k)": f"{poisson_pmf(i, lam):.6f}",
                     "P(X ≤ k)": f"{poisson_cdf(i, lam):.6f}"}
                    for i in range(display_max + 1)]
            st.table(rows)

        chart_data = {str(i): poisson_pmf(i, lam) for i in range(display_max + 1)}
        st.bar_chart(chart_data)

    # ── Normal / Z-Score ──────────────────────────────────────────────────────
    with tab3:
        st.subheader("Normal Distribution & Z-Score")
        st.latex(r"Z = \frac{x - \mu}{\sigma}")

        mode_choice = st.radio(
            "Mode", ["Z-Score lookup", "Raw value lookup"], horizontal=True
        )

        if mode_choice == "Z-Score lookup":
            z = st.number_input("Z-score", value=0.0, step=0.01, format="%.3f")
            prob_left = normal_cdf(z)
            prob_right = 1 - prob_left
            a1, a2, a3 = st.columns(3)
            a1.metric("Z", f"{z:.3f}")
            a2.metric("P(X ≤ Z) — left tail", f"{prob_left:.6f}")
            a3.metric("P(X > Z) — right tail", f"{prob_right:.6f}")
        else:
            col1, col2, col3 = st.columns(3)
            x_val = col1.number_input("Value (x)", value=0.0, step=0.1, format="%.3f")
            mu = col2.number_input("Mean (μ)", value=0.0, step=0.1, format="%.3f")
            sigma = col3.number_input("Std Dev (σ)", min_value=0.001, value=1.0, step=0.1, format="%.3f")

            z_val = z_score(x_val, mu, sigma)
            pdf_val = normal_pdf(x_val, mu, sigma)
            cdf_val = normal_cdf(x_val, mu, sigma)

            b1, b2, b3 = st.columns(3)
            b1.metric("Z-score", f"{z_val:.4f}")
            b2.metric("f(x) — PDF height", f"{pdf_val:.6f}")
            b3.metric("P(X ≤ x) — CDF", f"{cdf_val:.6f}")
