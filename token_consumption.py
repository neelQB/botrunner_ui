"""
token_consumption.py — Token usage panel for the latest assistant response.

Renders a compact 4-metric card showing input/output/cached/total tokens
from the most recent API response.  Place above Response Preview in the
right column.
"""

import streamlit as st


def render_token_consumption():
    """
    Card-style panel showing token usage for the latest assistant response.
    Call inside the right Streamlit column, above render_response_preview().
    """
    st.markdown("##### 🔢 Token Consumption")

    # Extract totals from consumption_info in the latest bot state
    totals = {}
    state = st.session_state.get("current_bot_state")
    if state and isinstance(state, dict):
        consumption_info = state.get("consumption_info") or {}
        if isinstance(consumption_info, dict):
            totals = consumption_info.get("totals") or {}

    input_tokens  = totals.get("input_tokens",  0) or 0
    output_tokens = totals.get("output_tokens", 0) or 0
    cached_tokens = totals.get("cached_tokens", 0) or 0
    total_tokens  = totals.get("total_tokens",  0) or 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Input",   f"{input_tokens:,}")
    col2.metric("Output",  f"{output_tokens:,}")
    col3.metric("Cached",  f"{cached_tokens:,}")
    col4.metric("Total",   f"{total_tokens:,}")

    st.divider()