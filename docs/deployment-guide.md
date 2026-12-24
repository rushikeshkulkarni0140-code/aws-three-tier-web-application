# Deployment Guide

## 1. Project Introduction

This project demonstrates deployment of a three-tier web application using AWS EC2, Amazon RDS MySQL, and an Application Load Balancer.

The infrastructure was configured using the AWS Management Console.

## 2. AWS Environment Setup

The initial setup involved selecting an AWS region and creating an EC2 key pair for secure server access.

## 3. VPC and Network Setup

A custom VPC was created with public and private subnets across two Availability Zones.

The network was designed to separate public-facing components from backend resources.

## 4. Security Group Configuration

Three security groups were configured:

- ALB-SG: Allows public web traffic.
- EC2-SG: Allows application traffic from ALB-SG.
- RDS-SG: Allows database traffic from EC2-SG.

## 5. Flask Application Deployment

An EC2 instance was launched in a public subnet for initial application testing.

A Flask web application was deployed and tested through HTTP access.

## 6. Amazon RDS Setup

A private Amazon RDS MySQL database was provisioned in private database subnets.

## 7. Application Load Balancer Setup

A second EC2 instance was deployed in another Availability Zone.

An Application Load Balancer and target group were configured to distribute requests across the application instances.

## 8. Validation

The ALB URL was used to verify application access.

Target group health checks were used to monitor the registered EC2 instances.

## 9. Failover Test

Flask was stopped on one application instance.

The ALB health checks detected the unhealthy target and routed requests to the remaining healthy instance.

## 10. Result

The deployment demonstrated network segmentation, controlled access between tiers, database isolation, load balancing, and application-level failover testing.
