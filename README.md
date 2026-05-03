# 🌐 Network Traffic Analyzer

A web-based network traffic analysis tool built with **Flask** and **Scapy**. Upload `.pcap` capture files and get instant visual insights into your network traffic — protocol distribution, top ports, source IPs, and suspicious packet detection.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-lightgrey?logo=flask)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- **PCAP Upload** — Drag-and-drop or browse to upload `.pcap`, `.pcapng`, or `.cap` files
- **Protocol Distribution** — Bar chart showing TCP / UDP / OTHER breakdown
- **Top Destination Ports** — Identifies the 5 most targeted ports
- **Top Source IPs** — Pie chart of the most active source addresses
- **Packet Size Distribution** — Histogram of packet sizes across the capture
- **Suspicious Packet Detection** — Flags packets on high ports (>1024) or SSH (port 22)
- **Interactive Charts** — Powered by Plotly for zoom, hover, and export

---

## 📸 Screenshots

| Upload Page | Analysis Dashboard |
|:-----------:|:------------------:|
| Clean drag-and-drop interface | Interactive Plotly charts with stats |

---

## 🛠️ Tech Stack

| Layer     | Technology |
|-----------|------------|
| Backend   | Python, Flask |
| Packet Analysis | Scapy |
| Data Processing | Pandas |
| Visualization   | Plotly |
| Frontend  | HTML, CSS, JavaScript |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Npcap (Windows) or libpcap (Linux/macOS) for Scapy

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Manojkondalwade/network-traffic-analyzer.git
   cd network-traffic-analyzer
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate        # Linux/macOS
   venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install flask scapy pandas plotly
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser** and navigate to `http://127.0.0.1:5000`

---

## 📂 Project Structure

```
network-traffic-analyzer/
├── app.py                  # Flask backend + Scapy analysis logic
├── templates/
│   ├── index.html          # Upload page (drag-and-drop UI)
│   └── dashboard.html      # Analysis dashboard with Plotly charts
├── uploads/                # Temporary upload directory
├── .gitignore
└── README.md
```

---

## 📖 How It Works

1. **Upload** a `.pcap` file through the web interface
2. **Scapy** parses every packet and extracts: source/destination IPs, protocol (TCP/UDP/OTHER), destination port, and packet size
3. **Pandas** aggregates the data and flags suspicious packets (ports > 1024 or port 22)
4. **Plotly** generates four interactive charts rendered on the dashboard
5. Results are displayed with total packet count and suspicious packet count

---

## ⚠️ Suspicious Packet Logic

A packet is flagged as **suspicious** if:
- Destination port is **greater than 1024** (non-standard / ephemeral)
- Destination port is **22** (SSH — potential brute-force target)

> This is a basic heuristic for educational purposes. Production IDS/IPS systems use far more sophisticated detection methods.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Manoj Kondalwade**

---

> Built for learning network analysis and cybersecurity fundamentals 🔒
