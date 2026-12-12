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

<img width="534" height="331" alt="image" src="https://github.com/user-attachments/assets/5ed6a2ec-c153-42f0-bc36-be499b152080" />


### Guidelines
The lab build must be treated as a live production environment, accounting for potential link and hardware (hard drive) failures. Designs are validated in **GNS3** prior to physical rack deployment (Cisco Packet Tracer is strictly prohibited), culminating in a live prototype demonstration on physical equipment. Security hardening and Group Policies must align with the **ASD Essential Eight** (minimum three compliant GPOs) and the **Australian Information Security Manual (ISM)**, while project governance is managed through the Group Discussion Forum (GDF) under a team Code of Conduct based on the **ACS Code of Ethics** and WHS legislation.

### Hardware
The physical and virtual topology is built around five enterprise Cisco routers and Layer 3 switches interconnected via **Optical MMF** (backbone and WAN links) and **Ethernet** (LAN and DMZ links). Physical desktop hosts run hypervisors (such as Hyper-V) to support Windows Server and Linux VMs, ensuring at least one Domain Controller is deployed per site—including a **Read-Only Domain Controller (RODC)** at *Two Rivers* to mitigate physical security risks. At the perimeter, dual Enterprise Edge routers connect to a simulated ISP cloud, an isolated **DMZ** segment managed by Cyberdyne, and a remote client endpoint.

### Requirements
The merged solution must seamlessly integrate Cisco networking (EIGRP, Single-Area OSPF/OSPFv3, inter-domain eBGP peering, SVIs, and PAT/Static NAT) with a multi-domain Windows Server Active Directory environment. Key identity and service deliverables include a two-way transitive trust, Global Catalog placement, AD Sites and Services replication, cross-domain DNS resolution, Single Sign-On (SSO), fault-tolerant DFS file services (`HERID_FEL`), and **WSUS** patch management. Finally, the deployment requires centralized traffic monitoring and telemetry (Syslog, SNMP, and NetFlow/LibreNMS across the Enterprise Edge), a proposed enterprise communication and antivirus solution, and comprehensive technical documentation containing topology diagrams, rack cabling photos, and test verification logs.

---

## Folder Structure

| Folder | Name | Description |
| :--- | :--- | :--- |
| **1** | Project Documentation | Network and Project Documentation submitted |
| **2** | Network Device Configs | IOS configs for the devices |
| **3** | Domain and Network Topology | Topology diagrams of the network at the logical and physical level. Also includes the domain topology. |
| **4** | Website Files |  Mock HTML files for the DMZ web server and for each of the domains internal websites|
| **5** | Python testing Scripts | Python scripts for ping testing |
| **6** | Screenshots and Vidoes | Screenshots and videos of the tests / proofs |
| **7** | Project Management | Documents and spreadsheets relating the project management |
| **8** | Lab Photos | Photos of us working in the lab (no faces) |
| **9** | Final Presentation | Slide Deck / handouts of the final presentation |
