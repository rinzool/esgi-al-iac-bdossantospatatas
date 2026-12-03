import boto3

REGION = "eu-west-3"
PROFILE = "esgi"
#initier la session
session = boto3.Session(profile_name=PROFILE, region_name=REGION)
#creer le client s3
s3 = session.client("s3")
