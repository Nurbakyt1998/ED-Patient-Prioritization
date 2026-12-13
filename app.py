
"""Interactive dashboard for emergency department simulation."""

import pandas as pd
import streamlit as st
from dataclasses import asdict

from patient import generate_patients
from simulator import (
    EmergencyDepartment,
    compare_strategies,
    STRATEGIES
)


st.set_page_config(
    page_title="ED Patient Prioritization Simulator",
    page_icon="🏥",
    layout="wide"
)

st.title("Emergency Department Patient Prioritization Simulator")

st.markdown(
    "Compare patient scheduling strategies and explore how "
    "treatment duration and physician availability affect waiting times."
)

st.sidebar.header("Simulation Settings")

num_patients = st.sidebar.slider(
    "Number of patients",
    min_value=50,
    max_value=1000,
    value=100,
    step=50
)

num_doctors = st.sidebar.slider(
    "Number of doctors",
    min_value=1,
    max_value=20,
    value=5
)

seed = st.sidebar.number_input(
    "Random seed",
    min_value=0,
    max_value=100000,
    value=42,
    step=1
)

patients = generate_patients(num_patients, int(seed))

patient_df = pd.DataFrame(
    [asdict(patient) for patient in patients]
)

comparison = pd.DataFrame(
    compare_strategies(patients, num_doctors)
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Patients", num_patients)
col2.metric("Available Doctors", num_doctors)
col3.metric("Scheduling Strategies", len(STRATEGIES))

tab1, tab2, tab3 = st.tabs([
    "Patient Data",
    "Strategy Comparison",
    "ED Size Analysis"
])


with tab1:
    st.header("Explore Synthetic Patient Data")

    selected_levels = st.multiselect(
        "Filter by triage level",
        options=[1, 2, 3, 4, 5],
        default=[1, 2, 3, 4, 5]
    )

    filtered = patient_df[
        patient_df["triage_level"].isin(selected_levels)
    ]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Patient Distribution by Triage Level")

    distribution = (
        filtered["triage_level"]
        .value_counts()
        .reindex([1, 2, 3, 4, 5], fill_value=0)
    )

    st.bar_chart(distribution)

    st.download_button(
        "Download Patient Data",
        data=filtered.to_csv(index=False),
        file_name="synthetic_patients.csv",
        mime="text/csv"
    )


with tab2:
    st.header("Compare Scheduling Strategies")

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Average Waiting Time (Minutes)")

    st.bar_chart(
        comparison.set_index("strategy")["average_wait"]
    )

    st.subheader("High-Acuity Patient Waiting Time (Minutes)")

    st.bar_chart(
        comparison.set_index("strategy")["average_urgent_wait"]
    )

    st.subheader("Waiting Time by Triage Level")

    all_results = []

    for strategy in STRATEGIES:
        department = EmergencyDepartment(
            num_doctors,
            strategy
        )

        all_results.extend(
            department.simulate(patients)
        )

    results_df = pd.DataFrame(all_results)

    triage_comparison = results_df.pivot_table(
        index="triage_level",
        columns="strategy",
        values="waiting_time",
        aggfunc="mean"
    )

    st.bar_chart(triage_comparison)

    selected_strategy = st.selectbox(
        "Explore individual treatment records",
        options=list(STRATEGIES)
    )

    st.dataframe(
        results_df[
            results_df["strategy"] == selected_strategy
        ],
        use_container_width=True,
        hide_index=True
    )


with tab3:
    st.header("Impact of Emergency Department Size")

    selected_sizes = st.multiselect(
        "Select numbers of doctors",
        options=list(range(1, 21)),
        default=[2, 5, 10]
    )

    if selected_sizes:
        size_results = []

        for size in sorted(selected_sizes):
            size_results.extend(
                compare_strategies(patients, size)
            )

        size_df = pd.DataFrame(size_results)

        st.dataframe(
            size_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Average Waiting Time by ED Size")

        wait_chart = size_df.pivot(
            index="num_doctors",
            columns="strategy",
            values="average_wait"
        )

        st.line_chart(wait_chart)

        st.subheader("High-Acuity Waiting Time by ED Size")

        urgent_chart = size_df.pivot(
            index="num_doctors",
            columns="strategy",
            values="average_urgent_wait"
        )

        st.line_chart(urgent_chart)

        st.subheader("Treatment Duration Effect")

        effect = wait_chart.copy()

        effect["Reduction (%)"] = (
            (
                effect["Priority"]
                - effect["Duration Priority"]
            )
            / effect["Priority"].replace(0, float("nan"))
            * 100
        ).round(2)

        st.dataframe(
            effect[[
                "Priority",
                "Duration Priority",
                "Reduction (%)"
            ]],
            use_container_width=True
        )

    else:
        st.info("Select at least one ED size.")


st.divider()

st.caption(
    "Educational simulation using synthetic data. "
    "Not validated for clinical decision-making."
)
