# Three-Tier Web Application on AWS EC2

## Project Overview

This project demonstrates the deployment of a Flask web application on AWS using two Amazon EC2 instances across two Availability Zones, an Application Load Balancer (ALB), and a private Amazon RDS for MySQL database.

The Application Load Balancer distributes incoming HTTP traffic between the EC2 instances. The Flask application connects to the RDS database using PyMySQL.

The application was successfully tested through the ALB and returned:

```text
Hello, connected to database: myappdb
```

## Architecture

```mermaid
flowchart TB
    Users["Internet users / browser"]
    Admin["Administrator<br/>Allowlisted public IP"]

    subgraph VPC["Custom AWS VPC · 10.0.0.0/16"]
        IGW["Internet Gateway"]

        subgraph Public["Public subnets · two Availability Zones"]
            ALB["Internet-facing Application Load Balancer<br/>HTTP 80 · health check GET /"]

            subgraph AZ1["Availability Zone 1 · ap-southeast-2a"]
                Pub1["Public Subnet 1<br/>CIDR not provided"]
                App1["EC2 App 1<br/>Flask + PyMySQL"]
            end

            subgraph AZ2["Availability Zone 2 · ap-southeast-2b"]
                Pub2["Public Subnet 2<br/>CIDR not provided"]
                App2["EC2 App 2<br/>Flask + PyMySQL"]
            end
        end

        subgraph DBGroup["Private RDS DB subnet group · two Availability Zones"]
            DBSubnet1["Private DB Subnet · AZ 1<br/>CIDR not provided"]
            DBSubnet2["Private DB Subnet · AZ 2<br/>CIDR not provided"]
            RDS[("Amazon RDS for MySQL<br/>Database: myappdb<br/>Instance: ap-southeast-2b<br/>Public access: disabled")]
        end
    end

    Users -->|HTTP 80 · allowed by ALB-SG| IGW
    IGW --> ALB
    ALB -->|HTTP 80 · EC2-SG allows ALB-SG| App1
    ALB -->|HTTP 80 · EC2-SG allows ALB-SG| App2
    App1 -->|MySQL 3306 · RDS-SG allows EC2-SG| RDS
    App2 -->|MySQL 3306 · RDS-SG allows EC2-SG| RDS
    Admin -.->|SSH 22 · allowlisted IP| App1
    Admin -.->|SSH 22 · allowlisted IP| App2

    classDef user fill:#e8f1ff,stroke:#2563eb,stroke-width:2px,color:#172033
    classDef gateway fill:#f2eaff,stroke:#7137c8,stroke-width:2px,color:#172033
    classDef loadbalancer fill:#fff3e0,stroke:#e87500,stroke-width:2px,color:#172033
    classDef app fill:#e8f7eb,stroke:#16823b,stroke-width:2px,color:#172033
    classDef database fill:#f2eaff,stroke:#7137c8,stroke-width:2px,color:#172033

    class Users,Admin user
    class IGW gateway
    class ALB loadbalancer
    class App1,App2 app
    class RDS database
```

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon VPC | Created an isolated network for the project |
| Subnets | Organized resources across two Availability Zones |
| Internet Gateway | Provided internet connectivity for public-facing resources |
| Amazon EC2 | Hosted the Flask application |
| Application Load Balancer | Distributed incoming application traffic |
| Target Group | Registered EC2 instances and monitored their health |
| Amazon RDS for MySQL | Hosted the application database |
| Security Groups | Controlled traffic between AWS resources |

## Project Features

- Custom VPC configuration using `10.0.0.0/16`.
- Public and private subnet configuration across two Availability Zones.
- Two EC2 instances running a Flask application.
- Private Amazon RDS for MySQL database.
- Application Load Balancer configuration.
- Target Group health checks.
- Application-to-database connectivity.
- Failover testing using Target Group health checks.

## Request Flow

1. A user accesses the application through the ALB DNS address.
2. The ALB receives the incoming HTTP request.
3. The ALB forwards the request to a healthy EC2 instance.
4. The Flask application connects to Amazon RDS using PyMySQL.
5. The database connection is verified.
6. The application returns the database name in the browser response.

## Security Group Configuration

Three separate Security Groups were configured to control communication between the AWS resources.

### 1. ALB-SG
- Allows inbound HTTP traffic on port 80 from the internet.

### 2. EC2-SG
- Allows inbound HTTP traffic on port 80 from ALB-SG.
- SSH access was used for instance administration.

### 3. RDS-SG
- Allows inbound MySQL traffic on port 3306 from EC2-SG.
- The database is not publicly accessible.

**Troubleshooting note:** During testing, a temporary HTTP rule restricted to the administrator's public IP was added to EC2-SG to access an EC2 instance directly. This was a troubleshooting step, not the normal application traffic path.

## Deployment Steps

The project was configured manually using the AWS Management Console and EC2 instances. Terraform was not used.

1. Selected the AWS Region and created an EC2 key pair.
2. Created a custom VPC.
3. Created public and private subnets across two Availability Zones.
4. Configured the required route tables and Internet Gateway.
5. Created three Security Groups for the ALB, EC2 instances and RDS database.
6. Created an Amazon RDS for MySQL database and configured the `myappdb` database.
7. Launched two EC2 instances in separate Availability Zones.
8. Installed Python, Flask and PyMySQL on the EC2 instances.
9. Configured the Flask application to connect to RDS.
10. Created an Application Load Balancer and Target Group.
11. Registered both EC2 instances with the Target Group.
12. Configured the health check path as `/`.
13. Tested the application through the ALB DNS address.

## Database Credentials and Security

Database credentials should not be stored directly in application source code or uploaded to GitHub.

The database password should be supplied through an environment variable such as `DB_PASSWORD`.

Never upload AWS access keys, private keys, passwords or other sensitive information to a public repository.

## Testing and Verification

### Application Connectivity

The Flask application successfully connected to the RDS MySQL database.

Successful browser response:

```text
Hello, connected to database: myappdb
```

### Load Balancer Testing

The application was accessed through the Application Load Balancer DNS address.

### Target Group Health Checks

The Target Group was used to monitor the health of both EC2 instances.

### Failover Testing

- Stopped the Flask application on one EC2 instance.
- The Target Group detected that the instance was unhealthy.
- The ALB stopped sending normal application traffic to the unhealthy target.
- Requests continued through the remaining healthy EC2 instance.
- Both targets were later shown as healthy after testing.

## Technologies Used

- Amazon VPC
- Amazon EC2
- Amazon RDS for MySQL
- Application Load Balancer
- Target Groups
- Security Groups
- Amazon Linux 2023
- Python
- Flask
- PyMySQL

## What I Learned

- Creating and configuring a VPC.
- Understanding public and private subnets.
- Working with EC2 instances across Availability Zones.
- Connecting a Flask application to an RDS MySQL database.
- Configuring an Application Load Balancer.
- Understanding Target Group health checks.
- Troubleshooting security group and connectivity issues.
- Testing traffic routing when an application instance becomes unhealthy.

## Future Improvements

The following are possible improvements for this project:

- Infrastructure automation using Terraform.
- CI/CD pipeline implementation.
- Improved application monitoring using Amazon CloudWatch.
- Moving application instances into private subnets for improved network security.

These improvements are planned and were not implemented as part of this project.

## Project Cleanup

After completing the project and testing, AWS resources should be deleted to  avoid unnecessary charges.

Resources to check include:

- Application Load Balancer
- EC2 instances
- Amazon RDS database
- NAT Gateway, if created
- Elastic IP addresses, if allocated
- Other associated project resources

Back up any database information you want to keep before deleting RDS.

## Project Information

- **Project Name:** Three-Tier Web Application on AWS EC2
- **Author:** Rushikesh Kulkarni
- **Year:** 2026
- **Platform:** Amazon Web Services (AWS)
- **Project Report:** [View PDF Report](project-report/aws-three-tier-web-application-project-pdf.pdf)

## Project Links

- **GitHub Repository:** [View Source Code](https://github.com/rushikeshkulkarni0140-code/aws-three-tier-web-application)
- **Project Report:** [View PDF Report](project-report/aws-three-tier-web-application-project-report.pdf)
- **Original Project:** [View on NextWork](https://nextwork.ai/projects/b279ccad-6ebb-4334-90a4-11998108db98)
