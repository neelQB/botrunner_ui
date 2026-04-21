"""
response_preview.py — Latest assistant response rendered as HTML.

Renders the most recent assistant message with full HTML support
(div, br, i, lists, emojis) so developers can see exactly what the
user will receive, without raw tags polluting the view.
"""

import streamlit as st

def render_response_preview():
    """
    Small card-style panel that shows the latest assistant response
    with proper HTML rendering.  Call inside the right Streamlit column,
    directly above render_inspector_panel().
    """
    st.markdown("##### 👁️ Response Preview")

    # Extract latest assistant message
    latest_response = ""
    for msg in reversed(st.session_state.get("messages", [])):
        if msg.get("role") == "assistant":
            latest_response = msg.get("content", "")
            break

    if st.session_state.get("pending_message") and st.session_state.get("processing"):
        raw_text = "⏳ Waiting for response…"
    elif latest_response:
        raw_text = latest_response
    else:
        raw_text = "No response yet. Send a message to see the preview."

    st.code(raw_text, language="html")

    st.divider()