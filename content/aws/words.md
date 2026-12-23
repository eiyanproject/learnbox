Words the AWS lessons use again and again. Every lesson and exam topic shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **AWS** | Amazon Web Services: servers, storage, databases and networks rented by use |
| **Region** | a separate geographic area with its own data centres, such as `us-east-1` |
| **Availability Zone**, **AZ** | one or more data centres in a Region, with their own power and network |
| **Multi-AZ** | running in more than one Availability Zone, so one can fail |
| **edge location** | a small AWS site close to users, used to answer them faster |
| **on-premises** | in your own building or data centre, not in the cloud |
| **serverless** | AWS runs and scales the servers; you see only your code or data |
| **ARN** | Amazon Resource Name: the full, unique name of one AWS resource |
| **CLI** | command-line interface: typing commands, here the `aws` command |
| **SDK** | a library that lets a program call AWS |
| **API call** | one request to an AWS service, such as "create a bucket" |
| **endpoint** | the network address that requests are sent to |
| **JSON** | a text format for data: `{ "key": "value" }` |
| **IAM** | Identity and Access Management: decides who can do what in an account |
| **IAM role**, **execution role** | an identity with permissions that a service or person takes on for a while |
| **IAM user** | an identity for one person or program, with its own credentials |
| **principal** | who a policy is about: a user, a role, a service or an account |
| **root user** | the account's first identity, which can do everything; use it as little as possible |
| **permissions boundary** | the most an identity can ever be allowed; it grants nothing itself |
| **resource policy** | a policy attached to a resource, saying who may use it |
| **bucket policy** | the resource policy of an S3 bucket |
| **key policy** | the resource policy of a KMS key |
| **least privilege** | giving only the permissions that are needed |
| **temporary credentials** | keys that stop working after a short time |
| **MFA** | multi-factor authentication: a second proof, such as a code from a phone |
| **STS** | Security Token Service: hands out temporary credentials |
| **SCP** | service control policy: limits what whole accounts in an organisation may do |
| **OU** | organizational unit: a folder of accounts in AWS Organizations |
| **cross-account** | from one AWS account to a resource in another |
| **EC2** | Elastic Compute Cloud: virtual machines rented by the second |
| **EC2 instance** | one virtual machine in EC2 |
| **instance type** | an instance's size, such as `t3.micro` |
| **AMI** | Amazon Machine Image: the disk image an instance starts from |
| **user data** | a script an instance runs the first time it starts |
| **EBS** | Elastic Block Store: disks for instances |
| **EFS** | Elastic File System: a shared file system that many instances use at once |
| **snapshot** | a saved copy of a disk or database at one moment |
| **launch template** | the saved settings for starting instances |
| **Auto Scaling group** | keeps a set number of instances running and replaces broken ones |
| **Spot Instance**, **Spot** | spare capacity at a big discount, which AWS can take back at two minutes' notice |
| **On-Demand** | paid for as you use it, with no commitment |
| **Savings Plan** | a lower price in return for promising an amount of use for one or three years |
| **VPC** | Virtual Private Cloud: your own private network in one Region |
| **subnet** | a part of a VPC's address range, in one Availability Zone |
| **public subnet** | a subnet with a route to the internet through an internet gateway |
| **private subnet** | a subnet with no direct route in from the internet |
| **route table** | the rules for where traffic leaving a subnet goes next |
| **internet gateway** | connects a VPC to the internet |
| **NAT gateway** | lets private instances reach the internet without being reachable from it |
| **security group** | a firewall around an instance; it holds only allow rules and lets answers back in |
| **network ACL**, **NACL** | a firewall around a subnet, with allow and deny rules; it does not remember connections |
| **VPC endpoint** | a private path from a VPC to an AWS service, not over the internet |
| **gateway endpoint** | the free kind of VPC endpoint, for S3 and DynamoDB only |
| **interface endpoint** | a VPC endpoint with a private address in your subnet; paid by the hour |
| **VPC peering** | a private link between two VPCs |
| **Transit Gateway** | a hub that joins many VPCs and office networks |
| **Direct Connect** | a private line from your building to AWS |
| **VPN** | an encrypted tunnel over the internet |
| **CIDR** | a way to write an address range: `10.0.0.0/16`; a smaller number after the slash means more addresses |
| **IP address** | a device's address on a network |
| **network interface** | a resource's connection to the network, with its address |
| **load balancer** | spreads requests over several servers and skips broken ones |
| **ALB** | Application Load Balancer: works with web requests and can route by path or host name |
| **NLB** | Network Load Balancer: works with plain connections, very fast, with fixed addresses |
| **target group** | the servers a load balancer sends requests to |
| **health check** | a regular test that a server still answers |
| **DNS** | the system that turns names into IP addresses |
| **Route 53** | AWS's DNS service |
| **CloudFront** | AWS's network of caches close to users |
| **CDN** | content delivery network: copies of your files kept close to users |
| **TTL** | time to live: how long a stored answer or item is kept |
| **TLS** | the encryption behind HTTPS |
| **HTTPS** | web traffic that is encrypted |
| **WAF** | web application firewall: blocks harmful web requests |
| **S3** | Simple Storage Service: stores files, called objects, in buckets |
| **bucket** | a container for objects in S3; its name is unique in the whole world |
| **versioning** | keeping every old copy when an object is changed or deleted |
| **lifecycle rule** | moves or deletes objects by itself after a number of days |
| **storage class** | a choice between price and speed of access for stored objects |
| **presigned URL** | a link that gives access to one object for a limited time |
| **Glacier** | S3's cheapest storage, for data you rarely need back |
| **RDS** | Relational Database Service: ordinary SQL databases that AWS looks after |
| **Aurora** | AWS's own database, which works like MySQL or PostgreSQL |
| **read replica** | a copy of a database that answers reads only |
| **standby** | a copy that waits to take over when the main one fails |
| **failover** | switching to the standby when the main one fails |
| **DynamoDB** | a serverless database that finds items by key |
| **partition key** | the part of a DynamoDB key that decides where an item is stored |
| **sort key** | the second part of a DynamoDB key, which puts items in order |
| **GSI** | global secondary index: lets a DynamoDB table be searched by another key |
| **ElastiCache** | a fast store in memory, running Redis, Valkey or Memcached |
| **caching** | keeping answers ready so the work need not be repeated |
| **Lambda function** | code that AWS runs for you when something happens |
| **cold start** | the extra wait when Lambda must first prepare a new copy of a function |
| **API Gateway** | the front door for an API: it checks, limits and passes on requests |
| **Step Functions** | runs a series of steps, with waiting, choices and retries |
| **state machine** | the drawn-out series of steps that Step Functions runs |
| **SQS** | Simple Queue Service: holds messages until a worker takes them |
| **SNS** | Simple Notification Service: sends one message to every subscriber |
| **EventBridge** | passes events to the services that should react to them |
| **Kinesis** | takes in a steady stream of data that several programs can read |
| **visibility timeout** | how long a message stays hidden while one worker handles it |
| **dead-letter queue**, **DLQ** | where messages go after failing too many times |
| **idempotent** | giving the same result when done twice as when done once |
| **decouple** | let two parts work without waiting for each other |
| **container image** | a packed program with everything it needs to run |
| **ECS** | Elastic Container Service: runs containers |
| **EKS** | Elastic Kubernetes Service: runs containers with Kubernetes |
| **ECR** | Elastic Container Registry: stores container images |
| **Fargate** | runs containers without any servers for you to look after |
| **task definition** | the description of a container to run: image, memory, role |
| **CloudFormation** | builds AWS resources from a template file |
| **infrastructure as code** | describing servers and networks in files instead of clicking |
| **drift** | a difference between a template and what really exists |
| **CloudWatch** | keeps metrics, logs and alarms |
| **CloudTrail** | records who made which API call and when |
| **AWS Config** | records how resources were set up over time and checks them against rules |
| **GuardDuty** | watches logs for signs of an attack |
| **X-Ray** | follows one request through all the services it touches |
| **metric** | a measured number over time, such as CPU use |
| **Systems Manager** | a set of tools for running and updating many servers |
| **Parameter Store** | keeps settings and small secrets |
| **Secrets Manager** | keeps passwords and changes them regularly |
| **KMS** | Key Management Service: keeps and uses encryption keys |
| **KMS key** | an encryption key that never leaves KMS |
| **envelope encryption** | data is locked with one key, and that key is locked with a KMS key |
| **at rest** | while stored on a disk |
| **in transit** | while moving over a network |
| **CodeBuild** | builds and tests code |
| **CodeDeploy** | puts a new version of a program on servers, functions or containers |
| **CodePipeline** | runs the steps from a code change to a release |
| **blue/green** | a new copy is started beside the old one, then the traffic is switched over |
| **canary** | a small share of users gets the new version first |
| **rollback** | going back to the version before |
| **RTO** | recovery time objective: how long you may be down |
| **RPO** | recovery point objective: how much recent data you may lose |
| **high availability** | still working when one part fails |
| **throughput** | how much gets done each second |
| **latency** | how long one answer takes |

| Name | What it means |
|---|---|
| `AccessDenied` | the caller is not allowed to do this |
| `Allow` | the statement gives permission |
| `Deny` | the statement forbids, and wins over every `Allow` |
| `sts:AssumeRole` | the action of taking on a role |
| `iam:PassRole` | permission to hand a role to a service |
