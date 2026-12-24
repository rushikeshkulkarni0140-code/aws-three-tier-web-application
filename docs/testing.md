# Testing and Validation

## 1. Objective

The purpose of testing was to verify application access, network connectivity, database isolation, load balancing, and failover behavior.

## 2. Flask Application Test

**Test:** Access the Flask application through the browser.

**Expected result:** The application responds to HTTP requests.

**Observed result:** The Flask application was successfully accessed during testing.

## 3. Security Group Test

**Test:** Verify the chained security group rules.

**Expected result:**
- ALB-SG allows public web traffic.
- EC2-SG allows application traffic from ALB-SG.
- RDS-SG allows database traffic from EC2-SG.

## 4. Database Configuration Test

**Test:** Verify that the RDS MySQL database is configured in private database subnets.

**Expected result:** The database is isolated from direct public internet access.

## 5. Target Group Health Test

**Test:** Review the target group health status.

**Expected result:** Registered application instances are monitored using health checks.

## 6. Failover Test

**Test:** Stop Flask on one EC2 instance and refresh the ALB URL.

**Observed result:** The stopped application instance was detected as unhealthy. Requests were routed to the remaining healthy instance.

## 7. Final Result

The tests demonstrated successful Flask application access, chained security group configuration, private database placement, ALB health checks, and automatic traffic rerouting during the failover test.
