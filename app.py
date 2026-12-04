
import streamlit as st
import pandas as pd
from datetime import datetime
import plotly.express as px
import random

search_query = ""



# ---------- PROFESSIONAL DASHBOARD DESIGN ----------
st.set_page_config(
    page_title="CyberShield | Threat Intelligence",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
/* Main background */
.stApp {
    background: linear-gradient(135deg, #07111f 0%, #101d32 100%);
    color: #e5edf7;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Headings */

h1 {
    color: #f0f8ff !important;
    font-weight: 800 !important;
    letter-spacing: -0.5px;
    text-shadow: 0 0 18px rgba(34, 211, 238, 0.16);
}

h2, h3 {
    color: #67e8f9 !important;
    font-weight: 700 !important;
    letter-spacing: 0.2px;
}


/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #14263e, #0d1b2e);
    border: 1px solid #284563;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.20);
}

/* Metric labels and values */
[data-testid="stMetricLabel"] {
    color: #9db6d3 !important;
}

[data-testid="stMetricValue"] {
    color: #48d9e8 !important;
    font-weight: 700;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #087fbd, #06b6d4);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 0.6rem 1rem;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #06b6d4, #22d3ee);
    color: #07111f;
    border: none;
}

/* Input boxes */
div[data-baseweb="select"] > div {
    background-color: #12243a;
    border-color: #34516f;
    border-radius: 8px;
}


/* Make form labels bright and readable */
.stSelectbox label,
.stTextInput label,
.stNumberInput label,
.stRadio label,
.stCheckbox label,
[data-testid="stWidgetLabel"] {
    color: #eaf4ff !important;
    font-weight: 600 !important;
}

/* Make dropdown text brighter */
div[data-baseweb="select"] span {
    color: #eaf4ff !important;
}

/* Improve general text readability */
.stMarkdown p,
.stCaption {
    color: #cbd9e8 !important;
}



/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #284563;
    border-radius: 10px;
    overflow: hidden;
}

/* Horizontal dividers */
hr {
    border-color: #29425e;
}

/* Captions */
.stCaption {
    color: #91a9c4;
}


/* Make expander headings readable */
.stExpander summary {
    color: #eaf4ff !important;
    background-color: #173047 !important;
}

.stExpander summary p {
    color: #eaf4ff !important;
}

.stExpander summary:hover {
    color: #67e8f9 !important;
}





/* Make download buttons readable normally and on hover */
div.stDownloadButton > button,
div.stDownloadButton > button p,
div.stDownloadButton > button span {
    background-color: #22d3ee !important;
    color: #0b1220 !important;
    border-color: #22d3ee !important;
    opacity: 1 !important;
}

div.stDownloadButton > button:hover,
div.stDownloadButton > button:hover p,
div.stDownloadButton > button:hover span {
    background-color: #67e8f9 !important;
    color: #0b1220 !important;
    border-color: #67e8f9 !important;
}



div.stDownloadButton > button:hover {
    background-color: #22d3ee !important;
    color: #0b1220 !important;
    border-color: #22d3ee !important;
}

div.stDownloadButton > button:hover p,
div.stDownloadButton > button:hover span {
    color: #0b1220 !important;
}




</style>
""", unsafe_allow_html=True)
# ---------- END DASHBOARD DESIGN ----------


# Page configuration
st.set_page_config(
    page_title="AI Honeypot Threat Intelligence",
    page_icon="🛡️",
    layout="wide"
)

# Dashboard title

st.markdown("""
<div style="
    background: linear-gradient(110deg, #10243a, #12334a);
    border: 1px solid #24516b;
    border-left: 5px solid #22d3ee;
    border-radius: 14px;
    padding: 24px 28px;
    margin-bottom: 22px;
">
    <div style="
        color: #67e8f9;
        font-size: 19px;
        font-weight: 800;
        letter-spacing: 1.5px;
    ">
        🛡️ CYBERSHIELD · SECURITY OPERATIONS CENTER
    </div>
    <h1 style="
        color: #f0f8ff;
        margin: 12px 0 8px 0;
        font-size: 30px;
    ">
        Honeypot &amp; Threat Intelligence
    </h1>
    <p style="
        color: #cbd9e8;
        margin: 0;
        font-size: 15px;
    ">
        Security monitoring · Threat analysis · Incident investigation
    </p>
    <div style="margin-top: 16px;">
        <span style="
            background: #123d35;
            color: #6ee7b7;
            border: 1px solid #24745c;
            border-radius: 20px;
            padding: 6px 12px;
            font-size: 12px;
            font-weight: 700;
        ">
            ● SIMULATION MODE — LOCAL DEMO
        </span>
    </div>
</div>
""", unsafe_allow_html=True)



st.subheader("Threat Intelligence & Security Monitoring Dashboard")

st.info(
    "Local defensive security prototype. "
    "All events displayed here are simulated."
)


st.divider()

# Simulated security events
st.header("📋 Security Event Log")

events = [
    {
        "Time": "10:01:12",
        "Source": "192.0.2.10",
        "Event": "Failed Login",
        "Severity": "Medium",
        "Status": "Flagged"
    },
    {
        "Time": "10:02:35",
        "Source": "192.0.2.15",
        "Event": "Repeated Login Failure",
        "Severity": "High",
        "Status": "Alert"
    },
    {
        "Time": "10:03:48",
        "Source": "192.0.2.20",
        "Event": "Unusual File Access",
        "Severity": "Critical",
        "Status": "Alert"
    },
    {
        "Time": "10:04:10",
        "Source": "192.0.2.25",
        "Event": "Normal Login",
        "Severity": "Low",
        "Status": "Allowed"
    }
]
if "security_events" not in st.session_state:
    st.session_state.security_events = events.copy()

#  summary metrics


st.subheader("Summary Metrics")

total_events = len(st.session_state.security_events)
suspicious_events = sum(1 for event in st.session_state.security_events if event["Severity"] in ["Critical", "High"])
critical_alerts = sum(1 for event in st.session_state.security_events if event["Severity"] == "Critical")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)
col2.metric("Suspicious Events", suspicious_events)
col3.metric("Critical Alerts", critical_alerts)
col4.metric("System Status", "Protected")


st.markdown("### 📋 Security Event Status Summary")

status_df = pd.DataFrame(st.session_state.security_events)

allowed_count = int((status_df["Status"] == "Allowed").sum())
alert_count = int((status_df["Status"] == "Alert").sum())
other_count = len(status_df) - allowed_count - alert_count

status_col1, status_col2, status_col3 = st.columns(3)

status_col1.metric("Allowed Events", allowed_count)
status_col2.metric("Alert Events", alert_count)
status_col3.metric("Other Statuses", other_count)


st.markdown("#### 📊 Event Status Distribution")

status_chart_df = pd.DataFrame({
    "Status": ["Allowed", "Alert", "Other"],
    "Count": [allowed_count, alert_count, other_count]
})

status_chart = px.pie(
    status_chart_df,
    names="Status",
    values="Count",
    title="Distribution of Security Event Statuses",
    hole=0.45,
    color="Status",
    color_discrete_map={
        "Allowed": "#22c55e",
        "Alert": "#ef4444",
        "Other": "#94a3b8"
    }
)



status_chart.update_layout(
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220",
    font_color="#e2e8f0",
    title_font_color="#22d3ee",
    legend_font_color="#e2e8f0"
)

st.plotly_chart(status_chart, use_container_width=True)



st.markdown("## 🛡️ Security System Overview")

overview_col1, overview_col2, overview_col3 = st.columns(3)

with overview_col1:
    st.info(
        "**Honeypot Simulation**\n\n"
        "Generates safe, simulated security events for demonstration."
    )

with overview_col2:
    st.info(
        "**Threat Intelligence**\n\n"
        "Summarizes suspicious activity and threat severity."
    )

with overview_col3:
    st.info(
        "**Incident Monitoring**\n\n"
        "Helps review and investigate Critical and High alerts."
    )



event_severity = st.selectbox(
    "Choose simulated event severity",
    ["Critical", "High", "Medium", "Low"]
)

if st.button("Generate Simulated Security Event"):
    new_event = {
        "Time": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
        
"Source": random.choice([
    "192.0.2.10",
    "192.0.2.15",
    "192.0.2.20",
    "192.0.2.25",
    "192.0.2.45"
]),

        "Event": "Simulated failed login attempt",
        "Severity": event_severity,
        "Status": "Alert"
    }
    st.session_state.security_events.append(new_event)
    st.rerun()


    st.session_state.security_events.append(new_event)
    st.rerun()

if st.button("🔄 Reset Simulation"):
    st.session_state.security_events = events.copy()
    st.rerun()

df = pd.DataFrame(st.session_state.security_events)


df = pd.DataFrame(st.session_state.security_events)


severity_options = ["All", "Critical", "High", "Medium", "Low"]
selected_severity = st.selectbox("Filter events by severity", severity_options)


search_query = st.text_input(
    "🔎 Search events by source IP or event description",
    placeholder="Example: 192.0.2.10 or login"
)


if selected_severity == "All":
    filtered_df = df
else:
    filtered_df = df[df["Severity"].astype(str).str.strip().str.lower() == selected_severity.strip().lower()]

    

if search_query.strip():
    search_mask = filtered_df.astype(str).apply(
        lambda row: row.str.contains(
            search_query.strip(),
            case=False,
            na=False,
            regex=False
        ).any(),
        axis=1
    )
    filtered_df = filtered_df[search_mask]




st.dataframe(filtered_df, use_container_width=True, hide_index=True)


st.subheader("🚨 Recent Security Alerts")

alert_filter = st.selectbox(
    "Filter Alerts by Severity",
    ["All", "Critical", "High"],
    key="alert_severity_filter"
)

alerts_df = pd.DataFrame(st.session_state.security_events)

alerts_df = alerts_df[
    alerts_df["Severity"].isin(["Critical", "High"])
].sort_values("Time", ascending=False)

critical_count = len(
    alerts_df[alerts_df["Severity"] == "Critical"]
)

st.metric("🔴 Critical Alerts", critical_count)

if critical_count > 0:
    st.error("Critical threat detected! Immediate investigation recommended.")
else:
    st.success("No critical threats detected in the current simulation.")

st.metric("Total High-Priority Alerts", len(alerts_df))


if alert_filter != "All":
    alerts_df = alerts_df[
        alerts_df["Severity"] == alert_filter
    ]


if alerts_df.empty:
    st.success("No critical or high-severity alerts at this time.")
else:
    st.dataframe(
        alerts_df[["Time", "Source", "Event", "Severity", "Status"]],
        use_container_width=True,
        hide_index=True
    )


st.markdown("### 📊 Security Report Summary")

report_df = pd.DataFrame(st.session_state.security_events)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Events", len(report_df))

with col2:
    st.metric(
        "Critical Events",
        len(report_df[report_df["Severity"] == "Critical"])
    )

with col3:
    st.metric(
        "High-Severity Events",
        len(report_df[report_df["Severity"] == "High"])
    )



st.markdown("## 📘 Project Information")

with st.expander("View project objective and methodology"):
    st.markdown("""
    **Objective:** Demonstrate a cybersecurity monitoring dashboard
    using safe, simulated honeypot events.

    **Methodology:**
    - Generate simulated security events.
    - Classify events by severity.
    - Visualize event sources and threat levels.
    - Filter Critical and High alerts.
    - Export event records as a CSV report.

    **Technology Stack:** Python, Streamlit, Pandas, and Plotly.

    **Current Limitation:** This prototype uses simulated data.
    It does not detect or respond to real network attacks.
    """)




st.download_button(
    label="📥 Download Security Report (CSV)",
    data=pd.DataFrame(
        st.session_state.security_events
    ).to_csv(index=False).encode("utf-8"),
    file_name="security_report.csv",
    mime="text/csv",
    type="primary"
)

st.markdown("---")


st.subheader("🕵️ Incident Investigation Report")

report_df = pd.DataFrame(st.session_state.security_events)

if not report_df.empty:
    critical_events = len(
        report_df[report_df["Severity"] == "Critical"]
    )
    high_events = len(
        report_df[report_df["Severity"] == "High"]
    )
    suspicious_events = report_df[
        report_df["Severity"].isin(["Critical", "High"])
    ]



    
    investigation_filter = st.selectbox(
        "Filter Investigation Events",
        ["All", "Critical", "High"],
        key="investigation_severity_filter"
    )

    if investigation_filter != "All":
        suspicious_events = suspicious_events[
            suspicious_events["Severity"] == investigation_filter
        ]


    st.write(f"**Total recorded events:** {len(report_df)}")
    st.write(f"**Critical events:** {critical_events}")
    st.write(f"**High-severity events:** {high_events}")

    st.markdown("#### Recommended Analyst Actions")

    if critical_events > 0:
        st.error(
            "Critical events found: investigate the affected event "
            "records and verify the source activity."
        )
    elif high_events > 0:
        st.warning(
            "High-severity events found: review source IPs and "
            "inspect the associated event descriptions."
        )
    else:
        st.success(
            "No Critical or High events in the current simulated records."
        )

    st.dataframe(
        suspicious_events[
            ["Time", "Source", "Event", "Severity", "Status"]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Download Investigation Report (CSV)",
        data=suspicious_events.to_csv(index=False).encode("utf-8"),
        file_name="investigation_report.csv",
        mime="text/csv",
        key="download_investigation_report"
    )



else:
    st.info("No events are available for investigation yet.")




st.subheader("Event Investigation Panel")



if not filtered_df.empty:
    selected_event = st.selectbox(
        "Select an event to investigate",
        filtered_df.index,
        format_func=lambda i: (
            f"{filtered_df.loc[i, 'Event']} — "
            f"{filtered_df.loc[i, 'Severity']}"
        )
    )


    "🔎 Search events by source IP or event description",
    placeholder="Example: 192.0.2.10 or login"



    st.write("**Event details**")
    st.write("Time:", filtered_df.loc[selected_event, "Time"])
    st.write("Source:", filtered_df.loc[selected_event, "Source"])
    st.write("Event:", filtered_df.loc[selected_event, "Event"])
    st.write("Severity:", filtered_df.loc[selected_event, "Severity"])
    st.write("Status:", filtered_df.loc[selected_event, "Status"])
else:
    st.info("No events match the selected filter.")


# Severity chart
st.header("📊 Event Severity Overview")

severity_counts = (
    df["Severity"]
    .value_counts()
    .reindex(["Low", "Medium", "High", "Critical"], fill_value=0)
)


import plotly.express as px

severity_chart = px.pie(
    names=severity_counts.index,
    values=severity_counts.values,
    hole=0.58,
    title="Security Event Severity Distribution",
    color=severity_counts.index,
    color_discrete_map={
        "Critical": "#ff4b5c",
        "High": "#ff9f43",
        "Medium": "#f7d154",
        "Low": "#21d4a3"
    }
)

severity_chart.update_traces(
    textposition="inside",
    textinfo="percent+label",
    marker=dict(line=dict(color="#0b1220", width=3))
)

severity_chart.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="#eaf4ff",
    title_font_color="#67e8f9",
    legend_title_text="Severity",
    margin=dict(t=65, b=20, l=20, r=20)
)

st.plotly_chart(severity_chart, use_container_width=True)



st.markdown("### 🚦 Severity Count Summary")

severity_columns = st.columns(4)

for column, severity in zip(
    severity_columns,
    ["Critical", "High", "Medium", "Low"]
):
    with column:
        st.metric(
            label=f"{severity} Events",
            value=int(severity_counts.get(severity, 0))
        )



st.header("Attack Source Analysis")

source_counts = pd.DataFrame(
    st.session_state.security_events
)["Source"].value_counts()

st.markdown("#### Attack Source Event Counts")
st.dataframe(source_counts.rename("Number of Events"), use_container_width=True)


source_chart = px.bar(
    x=source_counts.index.astype(str),
    y=source_counts.values,
    title="Attack Source Analysis",
    labels={
        "x": "Attack Source",
        "y": "Number of Events"
    }
)

source_chart.update_traces(
    marker_color="#22d3ee"
)

source_chart.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="#eaf4ff",
    title_font_color="#67e8f9",
    xaxis=dict(title="Attack Source", gridcolor="#263b52"),
    yaxis=dict(title="Number of Events", gridcolor="#263b52"),
    showlegend=False
)



event_df = pd.DataFrame(st.session_state.security_events).copy()
event_df["Time"] = pd.to_datetime(
    event_df["Time"], format="%H:%M:%S", errors="coerce"
).dt.strftime("%H:%M:%S")

timeline_counts = (
    event_df.dropna(subset=["Time"])
    .assign(
        **{
            "Threat Score": event_df["Severity"].map({
                "Critical": 4,
                "High": 3,
                "Medium": 2,
                "Low": 1
            })
        }
    )
    .sort_values("Time")
)


st.subheader("Attack Activity Over Time")


timeline_chart = px.line(
    timeline_counts,
    x="Time",
    y="Threat Score",
    markers=True,
    title="Simulated Threat Severity Over Time",
    labels={
        "Time": "Event Time",
        "Threat Score": "Threat Score"
    }
)

timeline_chart.update_traces(
    line=dict(color="#22d3ee", width=3),
    marker=dict(color="#67e8f9", size=10)
)

timeline_chart.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="#eaf4ff",
    title_font_color="#67e8f9",
    xaxis=dict(title="Event Time", gridcolor="#263b52"),
    yaxis=dict(
        title="Threat Score",
        gridcolor="#263b52",
        rangemode="tozero"
    ),
    showlegend=False
)


st.plotly_chart(timeline_chart, use_container_width=True)


st.caption(
    "Threat Score Scale: Low = 1 | Medium = 2 | "
    "High = 3 | Critical = 4. "
    "This timeline uses simulated security events."
)


source_chart = px.bar(
    x=source_counts.index.astype(str),
    y=source_counts.values,
    title="Attack Source Activity",
    labels={"x": "Attack Source", "y": "Number of Events"}
)


st.caption(
    "Analysis uses simulated event sources for demonstration only."
)

if not source_counts.empty:
    top_source = source_counts.idxmax()
    source_total = source_counts.max()

    st.success(
        f"Most frequently observed source: {top_source} "
        f"({source_total} events)"
    )

st.header("Threat Intelligence")

st.info(
    "Detected event: Simulated failed login attempt"
)

st.warning(
    "Risk level: High — repeated failed login attempts "
    "may indicate an attempt to guess account credentials."
)

st.write(
    "Recommended action: Review suspicious login activity "
    "and investigate repeated attempts."
)

st.caption(
    "Demonstration only — events are simulated; "
    "no live threat intelligence is collected."
)

st.header("Dynamic Security Alert Summary")

high_count = sum(
    1 for event in st.session_state.security_events
    if event["Severity"] == "High"
)

critical_count = sum(
    1 for event in st.session_state.security_events
    if event["Severity"] == "Critical"
)

if critical_count > 0:
    st.error(f"Critical security alerts: {critical_count}")
elif high_count > 0:
    st.warning(f"High-severity security alerts: {high_count}")
else:
    st.success("No High or Critical events currently recorded.")

st.header("Security Analyst Recommendations")

st.write("Recommended response based on event severity:")

st.markdown("""
- **Critical:** Investigate immediately and isolate the affected system if needed.
- **High:** Review suspicious login attempts and check for repeated activity.
- **Medium:** Monitor the source and review related security events.
- **Low:** Record the event and continue routine monitoring.
""")

st.info(
    "These recommendations are rule-based examples for simulated "
    "security events, not automated actions on a real system."
)


st.header("Attack Pattern Analysis")

st.write("Common patterns to investigate:")

st.markdown("""
- **Repeated login failures:** May indicate password guessing.
- **Unusual access attempts:** May indicate attempts to access restricted resources.
- **High-severity events:** Should receive priority during security review.
""")

st.info(
    "Pattern descriptions are illustrative. This prototype uses "
    "simulated events and does not confirm real attacks."
)


# Footer
st.divider()
st.caption(
    "Academic project prototype | Simulated data only | "
    f"Dashboard opened at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)
