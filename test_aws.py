import boto3

# Connect using our dedicated read-only AWS profile
session = boto3.Session(
    profile_name="neaura-mcp",
    region_name="ap-south-1"
)

# Create EC2 client
ec2 = session.client("ec2")

# Get EC2 instances
response = ec2.describe_instances()

print("\n=== EC2 INSTANCES ===")

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print(f"Instance ID : {instance['InstanceId']}")
        print(f"State       : {instance['State']['Name']}")
        print(f"Type        : {instance['InstanceType']}")
        print(f"Private IP  : {instance.get('PrivateIpAddress', 'N/A')}")
        print(f"Public IP   : {instance.get('PublicIpAddress', 'N/A')}")
        print("-" * 40)

print("\nAWS connection successful!")