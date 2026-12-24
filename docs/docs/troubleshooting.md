# Troubleshooting Notes

## Issue 1: Unable to Access the Flask Application Directly

### Problem

The Flask application was running on EC2, but direct browser access was blocked.

### Cause

The EC2 security group initially allowed HTTP traffic from the Application Load Balancer security group only.

The browser request was coming directly from the user's public IP instead.

### Resolution

A temporary inbound HTTP rule on port 80 was added to the EC2 security group, restricted to the tester's public IP address using a /32 source range.

### Important

Do not publish the actual public IP address in this document.

The temporary testing rule should not be treated as the permanent application access design.

## Issue 2: Understanding ALB Target Health

### Problem

An application instance became unavailable during the failover test.

### Investigation

The Flask service was stopped on one EC2 instance.

The target group's health checks detected that the instance was unhealthy.

### Result

The Application Load Balancer routed requests to the remaining healthy EC2 instance.

## Lessons Learned

- Security group rules must match the intended traffic source.
- Direct EC2 testing and ALB-based access are different traffic paths.
- Target group health checks are important for detecting unhealthy application instances.
- Troubleshooting should verify both the application service and AWS network rules.
