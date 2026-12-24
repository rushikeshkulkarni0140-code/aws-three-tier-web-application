# AWS Security Design

## 1. Overview

Security groups were used to control communication between the Application Load Balancer, EC2 application instances, and RDS database.

The project follows a chained security group design.

## 2. ALB-SG

Purpose: Control incoming web traffic to the Application Load Balancer.

- Allows public web traffic to reach the load balancer.
- Acts as the entry point for application requests.

## 3. EC2-SG

Purpose: Restrict access to the application instances.

- Allows application traffic from ALB-SG.
- Prevents unrestricted direct access through the normal load balancer traffic path.

During initial browser testing, a temporary HTTP rule restricted to the tester's public IP was added to the EC2 security group.

## 4. RDS-SG

Purpose: Protect the database tier.

- Allows database traffic only from EC2-SG.
- Does not allow direct public database access.

## 5. Security Outcome

The chained security groups demonstrate controlled communication between infrastructure tiers and help reduce unnecessary network exposure.
