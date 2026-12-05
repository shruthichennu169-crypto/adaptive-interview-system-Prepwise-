export const osi = {
  id: "osi",
  title: "OSI & TCP/IP Model",
  concepts: [
    {
      id: "c1",
      title: "The OSI Model — 7 Layers",
      explanation: "The OSI (Open Systems Interconnection) model is a conceptual framework that standardizes network communication into 7 layers. Each layer has a specific responsibility and communicates only with the layers directly above and below it. The mnemonic 'Please Do Not Throw Sausage Pizza Away' helps remember the layers from bottom to top.",
      keyPoints: [
        "Layer 7 — Application: HTTP, FTP, SMTP, DNS",
        "Layer 6 — Presentation: encryption, compression, encoding (SSL/TLS)",
        "Layer 5 — Session: manages sessions between applications",
        "Layer 4 — Transport: TCP (reliable), UDP (fast), port numbers",
        "Layer 3 — Network: IP addressing, routing (routers)",
        "Layer 2 — Data Link: MAC addresses, frames (switches)",
        "Layer 1 — Physical: bits over cables, Wi-Fi signals",
      ],
      code: `# Analogy: Sending a letter through the OSI model

# Application (Layer 7): You write the letter (HTTP request)
request = "GET /index.html HTTP/1.1\\nHost: example.com"

# Presentation (Layer 6): Encrypt/encode the data
import base64
encoded = base64.b64encode(request.encode())

# Transport (Layer 4): Add port numbers (TCP segment)
tcp_segment = {
    "src_port": 54321,
    "dst_port": 80,       # HTTP port
    "data": encoded,
    "seq": 1000,
    "ack": 0,
}

# Network (Layer 3): Add IP addresses (IP packet)
ip_packet = {
    "src_ip": "192.168.1.10",
    "dst_ip": "93.184.216.34",  # example.com
    "data": tcp_segment,
    "ttl": 64,
}

# Data Link (Layer 2): Add MAC addresses (Ethernet frame)
frame = {
    "src_mac": "AA:BB:CC:DD:EE:FF",
    "dst_mac": "11:22:33:44:55:66",
    "data": ip_packet,
}

# Physical (Layer 1): Convert to bits and transmit
print("Transmitting bits over the wire...")`,
    },
    {
      id: "c2",
      title: "TCP vs UDP",
      explanation: "TCP (Transmission Control Protocol) provides reliable, ordered, error-checked delivery using a 3-way handshake (SYN, SYN-ACK, ACK). UDP (User Datagram Protocol) is connectionless and faster but unreliable. Choose TCP for accuracy (web, email, file transfer) and UDP for speed (video streaming, gaming, DNS).",
      keyPoints: [
        "TCP: connection-oriented, reliable, ordered, slower",
        "UDP: connectionless, unreliable, unordered, faster",
        "TCP 3-way handshake: SYN → SYN-ACK → ACK",
        "TCP uses flow control (sliding window) and congestion control",
        "UDP header is only 8 bytes; TCP header is 20+ bytes",
      ],
      code: `# Python TCP Server
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP
server.bind(('localhost', 8080))
server.listen(5)
print("TCP Server listening on port 8080")

conn, addr = server.accept()
print(f"Connected by {addr}")
data = conn.recv(1024)
conn.sendall(b"Hello from TCP server: " + data)
conn.close()

# Python TCP Client
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 8080))
client.sendall(b"Hello!")
response = client.recv(1024)
print(response.decode())
client.close()

# Python UDP (no connection needed)
udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # UDP
udp.sendto(b"Fast message", ('localhost', 9090))
data, addr = udp.recvfrom(1024)`,
    },
    {
      id: "c3",
      title: "IP Addressing & Subnetting",
      explanation: "An IP address is a 32-bit (IPv4) or 128-bit (IPv6) number identifying a device on a network. Subnetting divides a network into smaller sub-networks using a subnet mask. CIDR notation (e.g. 192.168.1.0/24) specifies how many bits are the network portion.",
      keyPoints: [
        "IPv4: 4 octets, e.g. 192.168.1.1 (32 bits)",
        "IPv6: 8 groups of 4 hex digits (128 bits)",
        "Subnet mask /24 = 255.255.255.0 → 256 addresses",
        "Private ranges: 10.x.x.x, 172.16-31.x.x, 192.168.x.x",
        "NAT translates private IPs to a public IP",
      ],
      code: `# Python: IP address and subnet calculations
import ipaddress

network = ipaddress.IPv4Network('192.168.1.0/24')
print(f"Network:    {network.network_address}")   # 192.168.1.0
print(f"Broadcast:  {network.broadcast_address}") # 192.168.1.255
print(f"Hosts:      {network.num_addresses - 2}") # 254
print(f"Netmask:    {network.netmask}")            # 255.255.255.0

# Check if IP is in subnet
ip = ipaddress.IPv4Address('192.168.1.50')
print(ip in network)  # True

# Subnetting: split /24 into two /25 networks
subnets = list(network.subnets(prefixlen_diff=1))
for s in subnets:
    print(s)  # 192.168.1.0/25 and 192.168.1.128/25`,
    },
  ],
  quiz: [
    {
      id: "q1",
      question: "Which OSI layer is responsible for routing packets between networks?",
      options: ["Data Link (Layer 2)", "Network (Layer 3)", "Transport (Layer 4)", "Session (Layer 5)"],
      answer: 1,
      explanation: "The Network layer (Layer 3) handles logical addressing (IP) and routing. Routers operate at this layer to forward packets between different networks.",
    },
    {
      id: "q2",
      question: "What is the TCP 3-way handshake sequence?",
      options: ["ACK → SYN → SYN-ACK", "SYN → SYN-ACK → ACK", "SYN → ACK → FIN", "CONNECT → ACCEPT → DATA"],
      answer: 1,
      explanation: "TCP establishes a connection with: (1) Client sends SYN, (2) Server responds SYN-ACK, (3) Client sends ACK. This ensures both sides are ready to communicate.",
    },
    {
      id: "q3",
      question: "Which protocol would you choose for live video streaming?",
      options: ["TCP", "UDP", "FTP", "SMTP"],
      answer: 1,
      explanation: "UDP is preferred for live video streaming because it is faster and lower latency. A few dropped packets are acceptable in video; retransmitting them (as TCP would) would cause worse delays.",
    },
    {
      id: "q4",
      question: "How many usable host addresses does a /24 subnet provide?",
      options: ["256", "255", "254", "128"],
      answer: 2,
      explanation: "A /24 subnet has 256 addresses (2^8). The first address is the network address and the last is the broadcast address, leaving 254 usable host addresses.",
    },
    {
      id: "q5",
      question: "At which OSI layer do switches operate?",
      options: ["Layer 1 — Physical", "Layer 2 — Data Link", "Layer 3 — Network", "Layer 4 — Transport"],
      answer: 1,
      explanation: "Switches operate at Layer 2 (Data Link) and use MAC addresses to forward frames within the same network. Routers operate at Layer 3 using IP addresses.",
    },
  ],
  problems: [
    { id: 1, title: "Identify the OSI Layer",          difficulty: "Easy",   solved: false, tags: ["OSI"],        description: "Given a list of protocols (HTTP, IP, TCP, Ethernet, SSL), identify which OSI layer each belongs to." },
    { id: 2, title: "Calculate Subnet Range",          difficulty: "Easy",   solved: false, tags: ["Subnetting"], description: "Given IP 10.0.0.0/22, find the network address, broadcast address, and number of usable hosts." },
    { id: 3, title: "TCP vs UDP Decision",             difficulty: "Easy",   solved: false, tags: ["TCP","UDP"],  description: "For each use case (DNS query, file download, video call, email), choose TCP or UDP and justify." },
    { id: 4, title: "Trace a Packet's Journey",        difficulty: "Medium", solved: false, tags: ["OSI","Routing"], description: "Describe what happens at each OSI layer when a browser requests https://example.com." },
    { id: 5, title: "Subnetting a /22 Network",        difficulty: "Medium", solved: false, tags: ["Subnetting"], description: "Divide 192.168.0.0/22 into 4 equal subnets. List the network address, broadcast, and host range for each." },
    { id: 6, title: "Design a Network Topology",       difficulty: "Hard",   solved: false, tags: ["Networking"], description: "Design a network for a company with 3 departments (50 hosts each) using a single /24 address space. Show subnets and routing." },
  ],
};
