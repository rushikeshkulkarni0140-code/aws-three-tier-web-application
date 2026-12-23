# aws-three-tier-web-application
Deployment of a three-tier web application using AWS EC2, RDS, VPC and Application Load Balancer.


<picture><source media="(prefers-color-scheme: dark)" srcset="https://nextwork.ai/static/nextwork-logo-paper.svg" /><img src="https://nextwork.ai/static/nextwork-logo-leather.svg" alt="NextWork" width="300" /></picture>

# Deploy a 3-Tier Web App on AWS EC2

**Project Link:** [View Project](https://nextwork.ai/projects/b279ccad-6ebb-4334-90a4-11998108db98)

**Author:** Rushikesh Kulkarni

---

![](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_fcg2t0o9)

## The Mission: Building a Production-Grade 3-Tier Web App

### Project goals and motivation

In this project, I'm building a secure 3-tier web application on AWS EC2, RDS, and an Application Load Balancer so that I can learn how to structure and scale production-ready cloud infrastructure.

## Configuring the AWS Environment

### Setting up the foundation

In this step, I'm setting up my AWS region and creating an EC2 key pair so that I can securely connect to my application servers and keep all my resources in the same location.

![Configuring the AWS Environment](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_zarr7bzf)

## Designing a Secure VPC with Network Segmentation

### Building public and private subnets

In this step, I'm building a custom VPC with public and private subnets across two Availability Zones and setting up three chained security groups so that my app has a secure, isolated network where database traffic is completely hidden from the internet.

![Designing a Secure VPC with Network Segmentation](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_adadjhtr)

### Enforcing least-privilege security group rules

Traffic from the internet can only reach the private database by passing through each tier in order because ALB-SG allows public web traffic from the internet, EC2-SG allows traffic only from ALB-SG, and RDS-SG allows database traffic only from EC2-SG.

## Deploying Flask on EC2

### Launching the app tier

In this step, I'm launching an EC2 instance in a public subnet and deploying a Flask web application on it so that I can verify my VPC network, subnets, and security groups are working together correctly to serve web traffic.

![Deploying Flask on EC2](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_htjtmywa)

### What a working page proves about the infrastructure

Seeing this page proves that my EC2 instance is running and reachable on the internet. My security group allows inbound HTTP traffic on port 80, and Flask is running and responding to requests.

What we fixed:\
\- Problem: EC2-SG only allowed HTTP traffic from the load balancer's security group (ALB-SG), so my browser was blocked.\
\- Fix: We added an HTTP rule on port 80 to EC2-SG with my public IP address (103.10.224.250/32) as the source.\
\- What stayed the same: The ALB-SG rule is still active for our future load balancer. The route table, network ACL, and Flask settings did not change.

## Connecting a Private RDS MySQL Database

### Wiring the database tier

In this step, I'm setting up a private Amazon RDS MySQL database in my private database subnets so that my Flask application has a secure and isolated place to store and retrieve data away from the public internet.

![Connecting a Private RDS MySQL Database](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_npm727sl)

![Connecting a Private RDS MySQL Database](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_h1xjeour)

## Achieving High Availability with an ALB Across Two Availability Zones

### Scaling with a load balancer

In this step, I'm setting up a second EC2 instance in a different Availability Zone and fronting them both with an Application Load Balancer so that I can make my application highly available and balance incoming web traffic across my servers.

### Why multi-AZ means high availability

This setup is highly available because it removes single points of failure by running your app in two physically separate datacenters (Availability Zones). If one EC2 instance or zone goes offline, the Application Load Balancer immediately detects the failure. It then routes all user traffic to the remaining healthy server, keeping your website online with zero downtime.

## Secret Mission: Proving ALB Failover with a Health Check Endpoint

![Secret Mission: Proving ALB Failover with a Health Check Endpoint](https://nextwork.ai/rushikesh-kulkarni/uploads/b279ccad-6ebb-4334-90a4-11998108db98_s78okc6v)

### Observing automatic traffic rerouting

In this project extension, I observed that when I stopped Flask on one instance and refreshed the ALB URL, the website stayed online without any downtime. The load balancer automatically detected that the stopped server was unhealthy through its failed health checks and directed all my web requests to the second, healthy EC2 instance instead. This seamless failover keeps our application completely online and proves that our high availability design works perfectly!

## Reflections and Takeaways

### Key tools and concepts learned

In this project, I learned how to build a secure, production-grade 3-tier web architecture on AWS.

The key tools and concepts I mastered include:\
1\. VPC Networking: Designing a virtual network with public subnets for public-facing components and private subnets to isolate backend resources across multiple Availability Zones.\
2\. Chained Security Groups: Restricting traffic flow so that the RDS database is only accessible by the EC2 app servers, and the EC2 instances are only accessible via the Application Load Balancer.\
3\. Amazon EC2 & Flask: Launching application instances to run a web server and using administrator (sudo) privileges to securely edit configuration files.\
4\. Amazon RDS: Provisioning a private MySQL database to store and isolate application data away from the public internet.\
5\. Application Load Balancer (ALB): Routing public web traffic across multiple instances and configuring health checks to achieve automatic server failover and high availability.

### Time and challenges

It took me about 4 hours to complete this project. This time was spent setting up the custom VPC network, launching the EC2 instances, provisioning the private RDS database, and configuring the Application Load Balancer to test automatic failover.

### Looking ahead

I did this project today to learn how to design, build, and secure a production-ready 3-tier web application with public and private subnets, chained security groups, and an Application Load Balancer on AWS.

Another skill I want to learn is using Infrastructure as Code (IaC) tools like Terraform to automate this entire multi-tier deployment, or setting up continuous CI/CD pipelines to deploy updates automatically.
