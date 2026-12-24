# Three-Tier Web App on AWS EC2

A small Flask application deployed across two Amazon EC2 instances behind an Application Load Balancer (ALB), with a private Amazon RDS for MySQL database. The app was tested through the ALB and returned `Hello, connected to database: myappdb`.

## Architecture

```mermaid
flowchart TB
    User[Internet Users]
    IGW[Internet Gateway]

    subgraph VPC["AWS VPC · 10.0.0.0/16"]
        ALB["Application Load Balancer<br/>Public · HTTP port 80<br/>Health checks"]

        subgraph App["Application Tier · Two Availability Zones"]
            EC2A["EC2 App 1<br/>Flask and PyMySQL<br/>Availability Zone A"]
            EC2B["EC2 App 2<br/>Flask and PyMySQL<br/>Availability Zone B"]
        end

        subgraph Private["Database Tier · Private Subnets"]
            RDS[("Amazon RDS for MySQL<br/>Database: myappdb<br/>Not publicly accessible")]
        end
    end

    User --> IGW
    IGW --> ALB
    ALB -->|HTTP port 80 · EC2 SG allows ALB SG| EC2A
    ALB -->|HTTP port 80 · EC2 SG allows ALB SG| EC2B
    EC2A -->|MySQL port 3306 · RDS SG allows app SG| RDS
    EC2B -->|MySQL port 3306 · RDS SG allows app SG| RDS

    classDef users fill:#DBEAFE,stroke:#2563EB,color:#172554,stroke-width:2px
    classDef gateway fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E,stroke-width:2px
    classDef loadbalancer fill:#FEF3C7,stroke:#D97706,color:#78350F,stroke-width:2px
    classDef app fill:#DCFCE7,stroke:#16A34A,color:#14532D,stroke-width:2px
    classDef database fill:#EDE9FE,stroke:#7C3AED,color:#3B0764,stroke-width:2px

    class User users
    class IGW gateway
    class ALB loadbalancer
    class EC2A,EC2B app
    class RDS database
```

## AWS components

| Tier | AWS resources | Purpose |
| --- | --- | --- |
| Web | Application Load Balancer and target group | Accepts HTTP traffic and checks app instance health |
| Application | Two EC2 instances in separate Availability Zones | Run the Flask app and connect to MySQL |
| Database | Private RDS for MySQL instance and DB subnet group | Stores the `myappdb` database without public access |
| Network | VPC `10.0.0.0/16`, public and private subnets, route tables, internet gateway | Separates public entry points from the private database tier |

## Request flow

1. A browser sends an HTTP request to the ALB.
2. The ALB forwards the request to a healthy EC2 instance running Flask.
3. Flask uses PyMySQL to query the RDS database.
4. The app returns the database name as a response.

## Security groups

The project uses separate security groups for the ALB, EC2 application tier, and RDS database:

- **ALB security group:** accepts web traffic on port 80.
- **EC2 application security group:** accepts app traffic from the ALB security group on port 80.
- **RDS security group:** accepts MySQL traffic from the EC2 application security group on port 3306.

The database is not publicly accessible. During troubleshooting, the project report describes temporarily allowing HTTP from the tester's public IP to an EC2 instance. Remove that temporary rule when direct browser access is no longer needed; the app tier should receive web traffic from the ALB only.

## Deployment outline

The resources for this project were configured in the AWS Console and on the EC2 instances. **Terraform was not used for this project.**

1. Create a VPC with public and private subnets in two Availability Zones.
2. Create security groups for the ALB, app instances, and database.
3. Create an RDS for MySQL instance in private subnets and create the `myappdb` database.
4. Launch two EC2 app instances in separate Availability Zones. Install Python, Flask, and PyMySQL, then run the Flask app on port 80.
5. Create an ALB and target group for port 80. Register both app instances and use `/` for the health check path.
6. Test the ALB response and verify the database connection.

## Database credentials

Do not put the RDS password in source code or in this README. Supply it to the Flask process through an environment variable such as `DB_PASSWORD`, and keep secrets out of GitHub. If a password was ever committed or shared, rotate it in RDS.

## Verification and failover

The successful browser response was:

```text
Hello, connected to database: myappdb
```

The project also tested ALB health checks by stopping Flask on one app instance. The load balancer marked that target unhealthy and sent requests to the remaining healthy instance. Both targets were later shown healthy in the target group.

## Technologies

- Amazon VPC, subnets, route tables, and security groups
- Amazon EC2 and Amazon Linux 2023
- Application Load Balancer and target group health checks
- Amazon RDS for MySQL
- Python, Flask, and PyMySQL

## Lessons learned

- How to separate a web, application, and database tier in a VPC
- How chained security group rules restrict traffic between tiers
- How an ALB health check detects an unavailable app instance
- How a Flask app connects to a private MySQL database

## Cleanup

To avoid ongoing AWS charges after the project, remove the ALB, EC2 instances, RDS database, NAT gateway (if present), and other project resources from the AWS Console. Back up any database data you want to keep before deleting RDS.
