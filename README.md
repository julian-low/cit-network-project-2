# Project Overview & Guidelines

> **Note:** This is a CIT project, sanitized version is shared with the instructor's permission.

---

## Capstone Project 2: Multi-Site Enterprise Network & System Administration Project
**Institution:** Canberra Institute of Technology (CIT)

- **Network & Security Engineering:** Engineered a dual-stack (IPv4/IPv6) multi-site enterprise network across 5 Cisco routers and Layer 3 switches using multi-mode fiber cabling, configuring EIGRP, OSPFv2/v3, inter-domain eBGP peering, PAT/Static NAT, 802.1Q VLAN segmentation, and VTY/perimeter ACLs.
- **Systems & Identity Administration:** Deployed and integrated multi-domain Windows Server environments (`westlands.com` and `eastern.net`) with two-way transitive trusts, a branch Read-Only Domain Controller (RODC), cross-domain DNS replication, fault-tolerant DFS Namespaces/Replication (`HERID_FEL`) with Access-Based Enumeration, WSUS, and ASD Essential Eight compliant GPOs.
- **DMZ & Telemetry Infrastructure:** Provisioned an isolated Linux/Windows DMZ hosting split-horizon DNS and web services, alongside a centralized LibreNMS, Syslog, SNMPv3, and Flexible NetFlow monitoring stack and a Python SLA ping monitor.

---

## Project Scenario: Enterprise Merger Infrastructure

This project simulates a corporate merger between **Westlands.com** (sites in *Andor* and *Two Rivers*) and **Eastern.net** (*Toman Head*), uniting their IT infrastructure into a single, resilient, and secure hybrid enterprise environment.

| Guidelines | Hardware | Requirements |
| :--- | :--- | :--- |
| • **Production Mindset:** Treat the lab build as a live production environment, accounting for link and hardware (drive) failures.<br>• **Prototyping:** Validate designs in **GNS3** prior to physical deployment (Cisco Packet Tracer is strictly prohibited).<br>• **Live Demonstration:** Present the working prototype on physical rack hardware.<br>• **Security Standards:** Align Group Policies and hardening with the **ASD Essential Eight** (minimum 3 compliant GPOs) and the **Australian Information Security Manual (ISM)**.<br>• **Governance:** Manage tasks via the Group Discussion Forum (GDF) and adhere to a team Code of Conduct based on the **ACS Code of Ethics** and WHS legislation. | • **Routing & Switching:** Enterprise Cisco routers and Layer 3 switches interconnected via **Optical MMF** (backbone/WAN links) and **Ethernet** (LAN/DMZ links).<br>• **Compute & Virtualization:** Physical desktop hosts running hypervisors (e.g., Hyper-V) to host Windows Server and Linux VMs.<br>• **Domain Infrastructure:** Dedicated servers deployed per domain, with at least one Domain Controller per site (including a **Read-Only Domain Controller (RODC)** at *Two Rivers*).<br>• **Perimeter & Edge:** Dual Enterprise Edge routers connecting to an external/ISP cloud, a **DMZ** segment, and remote client endpoints. | • **Cisco & Microsoft Synergy:** Integrate routing/switching (EIGRP, OSPF, eBGP, SVIs) with multi-domain Active Directory.<br>• **Identity & Trust:** Configure multi-domain trusts, Global Catalog placement, AD Sites and Services replication, and Single Sign-On (SSO).<br>• **Patching & Endpoint Security:** Commission **WSUS** for domain update management and propose an enterprise antivirus solution.<br>• **Traffic Monitoring:** Deploy network telemetry/packet capture tools (e.g., NetFlow/LibreNMS) across the Enterprise Edge.<br>• **Enterprise Services & Docs:** Propose an enterprise communication solution and deliver full topology diagrams, rack cabling photos, and test verification logs. |
