from flask import Flask, render_template, request
from scapy.all import rdpcap, IP, TCP, UDP
import pandas as pd
import plotly.graph_objects as go

app = Flask(__name__)


def analyze(pcap_path):
    packets = rdpcap(pcap_path)  
    data = []
    for packet in packets:
        if packet.haslayer(IP):
            data.append({
                "src_ip":   packet[IP].src,
                "dst_ip":   packet[IP].dst,
                "protocol": "TCP" if packet.haslayer(TCP)
                            else "UDP" if packet.haslayer(UDP)
                            else "OTHER",
                "port":     packet[TCP].dport if packet.haslayer(TCP)
                            else packet[UDP].dport if packet.haslayer(UDP)
                            else 0,
                "size":     len(packet)
            })

    df = pd.DataFrame(data)
    df["suspicious"] = (df["port"] > 1024) | (df["port"] == 22)

    # Chart 1 - Protocol Distribution
    proto_counts     = df["protocol"].value_counts()
    protocols        = ["TCP", "UDP", "OTHER"]
    proto_count_vals = [proto_counts.get(p, 0) for p in protocols]
    fig1 = go.Figure(go.Bar(
        x=protocols, y=proto_count_vals,
        marker_color="#7F77DD", text=proto_count_vals, textposition="outside"
    ))
    fig1.update_layout(title="Protocol Distribution", template="plotly_white")

    # Chart 2 - Top 5 Destination Ports
    port_series     = df[df["port"] != 0]["port"].value_counts().head(5)
    port_labels     = [str(p) for p in port_series.index.tolist()]
    port_count_vals = port_series.values.tolist()
    fig2 = go.Figure(go.Bar(
        x=port_labels, y=port_count_vals,
        marker_color="#E07B54", text=port_count_vals, textposition="outside"
    ))
    fig2.update_layout(title="Top 5 Destination Ports", template="plotly_white")

    # Chart 3 - Top 5 Source IPs
    ip_series = df["src_ip"].value_counts().head(5)
    fig3 = go.Figure(go.Pie(
        labels=ip_series.index.tolist(),
        values=ip_series.values.tolist(),
        textinfo="label+percent"
    ))
    fig3.update_layout(title="Top 5 Source IPs", template="plotly_white")

    # Chart 4 - Packet Size Distribution
    fig4 = go.Figure(go.Histogram(
        x=df["size"], nbinsx=20,
        marker_color="#4CAF82", opacity=0.85
    ))
    fig4.update_layout(title="Packet Size Distribution", template="plotly_white")

    return {
        "total":      len(df),
        "suspicious": int(df["suspicious"].sum()),
        "chart1":     fig1.to_html(full_html=False, include_plotlyjs="cdn"),
        "chart2":     fig2.to_html(full_html=False, include_plotlyjs=False),
        "chart3":     fig3.to_html(full_html=False, include_plotlyjs=False),
        "chart4":     fig4.to_html(full_html=False, include_plotlyjs=False),
    }

# ─── Routes ──────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["pcap_file"]
    file.save("uploaded.pcap")
    results = analyze("uploaded.pcap")   # call analyze here
    return render_template("dashboard.html",
        total=results["total"],
        suspicious=results["suspicious"],
        chart1=results["chart1"],
        chart2=results["chart2"],
        chart3=results["chart3"],
        chart4=results["chart4"]
    )

if __name__ == "__main__":
    app.run(debug=True)