# AWS Networking Design

## 1. Overview

The project uses a custom Amazon VPC to create an isolated network environment for the web application.

Public and private subnets were configured across two Availability Zones.

## 2. VPC

The VPC provides the main network boundary for the application infrastructure.

It contains the subnets and resources used by the application and database tiers.

## 3. Public Subnets

Public subnets are used for public-facing components and internet-facing access.

The initial Flask application test used an EC2 instance launched in a public subnet.

## 4. Private Subnets

Private subnets are used to isolate backend resources.

The Amazon RDS MySQL database was configured in private database subnets.

## 5. Availability Zones

Resources were deployed across two Availability Zones to support application availability and failover testing.

## 6. Traffic Flow

1. Internet users access the Application Load Balancer.
2. The ALB forwards requests to registered EC2 application instances.
3. The EC2 application tier can access the private RDS database according to its security group rules.

## 7. Networking Outcome

The project provided practical experience with VPC design, subnet segmentation, Availability Zones, and controlled communication between application tiers.
