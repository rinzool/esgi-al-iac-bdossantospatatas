import boto3

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-bdossantospatatas-tp2"
#initier la session
session = boto3.Session(profile_name=PROFILE, region_name=REGION)
#creer le client s3
s3 = session.client("s3")
try:
#creer le bucket
    s3.create_bucket(Bucket=BUCKET_NAME, CreateBucketConfiguration={'LocationConstraint': REGION})
except s3.exceptions.BucketAlreadyOwnedByYou as e:
    print(f"Error creating bucket: {e}")

s3.put_bucket_tagging(Bucket=BUCKET_NAME, Tagging={'TagSet': [{'Key': 'school', 'Value': 'esgi'},
                                                              {'Key': 'promotion', 'Value': 'al-m2'},
                                                              {'Key': 'user', 'Value': 'BDosSantosPatatas'},]})
upload_file = "source_code_paris.zip"
s3.upload_file('source_code/source_code_paris.zip', BUCKET_NAME, upload_file)