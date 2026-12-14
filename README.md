# TCP, TLS, PKI and Post-Quantum Security Analysis

## Cybersecurity Case Study 03

### Project Overview

This project investigates real TCP and TLS network communication inside an authorized Ubuntu ARM64 cybersecurity home laboratory.

The objective is to understand network connection establishment, TCP sequence and acknowledgment numbers, connection termination, TLS negotiation, cryptographic parameters and encrypted HTTPS communication through practical packet analysis.

## Laboratory Environment

- Host platform: Apple Silicon macOS
- Virtualization: UTM / QEMU
- Guest operating system: Ubuntu ARM64
- Network interface: enp0s1
- Packet analysis tools: tcpdump and TShark
- Cryptographic tools: OpenSSL

## Previously Observed TCP Results

- Total captured TCP packets: 44
- TCP connections: 2
- Source IPv4 address: 10.0.2.15
- Destination IPv4 address: 104.20.23.154
- Destination port: 443
- Client ephemeral ports: 57128 and 52782
- TCP connection establishment observed
- Graceful TCP connection termination observed

## Project Objectives

- Analyze real TCP connections.
- Understand TCP sequence and acknowledgment numbers.
- Investigate TCP flags and connection termination.
- Identify TLS Client Hello and Server Hello messages.
- Examine cryptographic negotiation.
- Understand digital certificates and public key infrastructure.
- Investigate encrypted network traffic from a security monitoring perspective.
- Preserve and validate network forensic evidence.

## Initial TLS Packet Analysis

The original TCP packet capture successfully passed SHA-256 integrity verification before TLS analysis.

Of the 44 captured TCP frames, 16 matched the TLS display filter.

Two Client Hello messages and two Server Hello messages were identified.

Both Client Hello messages contained the SNI hostname example.com.

The observed Client Hello-to-Server Hello response intervals were 63.104 ms and 61.315 ms, with a mean of approximately 62.210 ms.

The capture also contained encrypted TLS records and compatibility Change Cipher Spec messages.

Detailed inspection of negotiated protocol versions, cipher suites and key establishment parameters is part of the next analysis stage.

### Supporting Evidence

- [TLS Packet Summary](diagnostics/tls-packet-summary.txt)
- [TLS Packet Count](diagnostics/tls-packet-count.txt)
- [Initial TLS Analysis](diagnostics/tls-initial-analysis.txt)
- [Source PCAP Integrity](tests/pcap-integrity.txt)

## Verified Cipher Suite Negotiation

Both captured TCP connections negotiated TLS 1.3 using the TLS_AES_256_GCM_SHA384 cipher suite (0x1302).

The client advertised 30 cipher suites, including three TLS 1.3 cipher suites, eleven TLS 1.2 AEAD cipher suites and sixteen older CBC cipher suites.

Neither connection selected a CBC cipher suite or static RSA key transport.

This investigation demonstrates the importance of distinguishing advertised cryptographic capabilities from actual negotiated parameters.

### Supporting Evidence

- [Client Cipher Suites](diagnostics/client-cipher-suites.txt)
- [Server Negotiated Parameters](diagnostics/server-negotiated-parameters.txt)
- [Cipher Suite Analysis Report](diagnostics/tls-cipher-suite-analysis.txt)
- [TLS Version Negotiation](diagnostics/tls-version-negotiation.txt)

## Hybrid Post-Quantum Key Establishment

Both captured TLS 1.3 connections negotiated X25519MLKEM768 (group identifier 4588 or 0x11ec).

The client advertised eight supported groups and provided key shares for X25519MLKEM768 and X25519.

The server selected the hybrid group in both connections.

This demonstrates the practical use of classical X25519 key agreement combined with the ML-KEM-768 post-quantum key encapsulation mechanism in real HTTPS communication.

### Verified Security Parameters

| Parameter | Result |
|---|---|
| Protocol | TLS 1.3 |
| Cipher suite | TLS_AES_256_GCM_SHA384 |
| Key establishment | X25519MLKEM768 |
| Supported groups | 8 |
| Client key shares | 2 |
| Connections analyzed | 2 |

### Supporting Evidence

- [Key Establishment Evidence](diagnostics/tls-key-establishment.txt)
- [Hybrid Key Establishment Analysis](diagnostics/tls-key-establishment-analysis.txt)

## Hybrid Key Share Size Validation

The expected key share sizes of X25519MLKEM768 were verified against real captured TLS traffic.

| Key share | Expected | Observed | Result |
|---|---:|---:|---|
| Hybrid client | 1216 bytes | 1216 bytes | PASS |
| Hybrid server | 1120 bytes | 1120 bytes | PASS |
| X25519 client | 32 bytes | 32 bytes | PASS |

Both connections produced identical key share lengths.

The results demonstrate the increased cryptographic message sizes associated with hybrid post-quantum key establishment.

### Evidence

- [Key Share Lengths](diagnostics/tls-key-share-lengths.txt)
- [Hybrid Key Share Analysis](diagnostics/hybrid-key-share-analysis.txt)


## HKDF-SHA384 Key Derivation Demonstration

An educational Python implementation was developed to demonstrate HKDF extraction, expansion and key separation.

The implementation uses Python's built-in hashlib and hmac modules.

| Parameter | Result |
|---|---:|
| Synthetic input material | 64 bytes |
| Pseudorandom key | 48 bytes |
| Client demonstration key | 32 bytes |
| Server demonstration key | 32 bytes |
| Key separation test | PASS |
| Length validation | PASS |
| Independent output comparison | PASS |

All cryptographic inputs are synthetic. No actual TLS session secrets were recovered or published.

### Supporting Evidence

- [Python HKDF Implementation](scripts/hkdf_sha384_demo.py)
- [Execution Results](diagnostics/hkdf-sha384-results.txt)
- [Validation Report](tests/hkdf-validation.txt)

## X.509 Certificate Analysis

The server certificate was extracted from the saved OpenSSL connection output and examined using the openssl x509 utility.

| Property | Observed result |
|---|---|
| Subject | example.com |
| Issuer | Cloudflare TLS Issuing ECC CA 3 |
| Valid from | November 24, 2026 |
| Valid until | February 22, 2027 |
| Validity duration | Approximately 90 days |
| SAN | example.com, *.example.com |
| Fingerprint algorithm | SHA-256 |

The investigation demonstrates the importance of certificate identity, validity monitoring and cryptographic fingerprinting in network security.

### Supporting Evidence

- [Certificate Summary](diagnostics/certificates/leaf-certificate-summary.txt)
- [Subject Alternative Names](diagnostics/certificates/certificate-san.txt)
- [X.509 Analysis Report](diagnostics/certificates/x509-certificate-analysis.txt)

# Project Status

TCP packet capture and analysis: Verified.

TLS packet analysis: In progress.

Certificate analysis: Pending.

Final security validation: Pending.

## Security and Privacy

All practical exercises are conducted inside an authorized laboratory.

Original network captures are retained privately. Only reviewed and sanitized diagnostic evidence will be included in the public repository.

## Author

Kumar Sonal

Information Security Engineer | Master's Researcher in Critical Information Infrastructure Protection


## Visual Evidence

Screenshots documenting the laboratory investigation.

### 01 laboratory environment

![01 laboratory environment](screenshots/01-laboratory-environment.png)

### 02 source pcap integrity

![02 source pcap integrity](screenshots/02-source-pcap-integrity.png)

### 03 tls packet summary

![03 tls packet summary](screenshots/03-tls-packet-summary.png)

### 04 tls client hello

![04 tls client hello](screenshots/04-tls-client-hello.png)

### 05 tls server hello

![05 tls server hello](screenshots/05-tls-server-hello.png)

### 06 client supported versions

![06 client supported versions](screenshots/06-client-supported-versions.png)

### 07 client cipher suites

![07 client cipher suites](screenshots/07-client-cipher-suites.png)

### 08 client key share

![08 client key share](screenshots/08-client-key-share.png)

### 09 server selected version

![09 server selected version](screenshots/09-server-selected-version.png)

### 10 server selected cipher

![10 server selected cipher](screenshots/10-server-selected-cipher.png)

### 11 tls sni alpn

![11 tls sni alpn](screenshots/11-tls-sni-alpn.png)

### 12 pcap file access validation

![12 pcap file access validation](screenshots/12-pcap-file-access-validation.png)

### 13 tls hybrid key share lengths

![13 tls hybrid key share lengths](screenshots/13-tls-hybrid-key-share-lengths.png)

### 14 hkdf sha384 key derivation

![14 hkdf sha384 key derivation](screenshots/14-hkdf-sha384-key-derivation.png)

### 15 openssl environment

![15 openssl environment](screenshots/15-openssl-environment.png)

### 16 openssl certificate verification

![16 openssl certificate verification](screenshots/16-openssl-certificate-verification.png)

### 17 server certificate count

![17 server certificate count](screenshots/17-server-certificate-count.png)

### 18 x509 leaf certificate summary

![18 x509 leaf certificate summary](screenshots/18-x509-leaf-certificate-summary.png)

### 19 certificate subject alternative names

![19 certificate subject alternative names](screenshots/19-certificate-subject-alternative-names.png)

### 20 certificate cryptographic properties

![20 certificate cryptographic properties](screenshots/20-certificate-cryptographic-properties.png)

### 21 extracted certificate public key

![21 extracted certificate public key](screenshots/21-extracted-certificate-public-key.png)

### 22 certificate hostname validation

![22 certificate hostname validation](screenshots/22-certificate-hostname-validation.png)

