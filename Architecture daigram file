## Architecture

```mermaid
flowchart TB
    Users["Internet users"]
    Admin["Administrator · allowlisted public IP"]

    subgraph VPC["Custom AWS VPC · 10.0.0.0/16"]
        IGW["Internet Gateway"]

        subgraph Public["Public subnets · two Availability Zones"]
            ALB["Internet-facing Application Load Balancer<br/>HTTP 80 · health check GET /"]

            subgraph AZ1["Availability Zone 1"]
                Pub1["Public Subnet 1"]
                App1["EC2 App 1<br/>Flask + PyMySQL"]
            end

            subgraph AZ2["Availability Zone 2"]
                Pub2["Public Subnet 2"]
                App2["EC2 App 2<br/>Flask + PyMySQL"]
            end
        end

        subgraph DBGroup["Private RDS DB subnet group · two Availability Zones"]
            DBSubnet1["Private DB Subnet 1 · AZ 1"]
            DBSubnet2["Private DB Subnet 2 · AZ 2"]
            RDS[("Amazon RDS for MySQL<br/>Database: myappdb<br/>Instance: ap-southeast-2b<br/>Public access: disabled")]
        end
    end

    Users -->|HTTP 80| IGW
    IGW --> ALB
    ALB -->|HTTP 80 · EC2-SG allows ALB-SG| App1
    ALB -->|HTTP 80 · EC2-SG allows ALB-SG| App2
    App1 -->|MySQL 3306 · RDS-SG allows EC2-SG| RDS
    App2 -->|MySQL 3306 · RDS-SG allows EC2-SG| RDS
    Admin -.->|SSH 22 · allowlisted IP| App1
    Admin -.->|SSH 22 · allowlisted IP| App2

    DBSubnet1 -. "DB subnet group member" .- RDS
    DBSubnet2 -. "DB subnet group member" .- RDS
```
