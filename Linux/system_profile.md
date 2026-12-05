cat << 'EOF' > Linux/system_profile.md
# Workstation System Profile

| Component | Specification |
| :--- | :--- |
| CPU Model Name & Cores | [FROM lscpu — e.g., Intel Core i5-1240P (12 cores)] |
| Total RAM & Available RAM | [FROM free -h — e.g., 16Gi total / 9.4Gi available] |
| Primary Storage Size & Type | [FROM lsblk — e.g., 512G SSD] |
| Operating System & Kernel Version | [FROM uname -a — e.g., Ubuntu 24.04 LTS / Linux 6.8.0-45-generic] |

## Binary Number Representation

### 1. Decimal 75 to Binary (Repeated Division by 2)
- 75 ÷ 2 = 37 remainder **1**
- 37 ÷ 2 = 18 remainder **1**
- 18 ÷ 2 = 9 remainder **0**
- 9 ÷ 2 = 4 remainder **1**
- 4 ÷ 2 = 2 remainder **0**
- 2 ÷ 2 = 1 remainder **0**
- 1 ÷ 2 = 0 remainder **1**

Reading remainders from bottom to top: **75₁₀ = 1001011₂**
EOF

