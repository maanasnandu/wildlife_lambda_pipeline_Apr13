import json
import urllib.parse


def lambda_handler(event, context):
    """
    Triggered by S3. Analyzes the incoming file to see if it's an image.
    """
    # The event object contains an array of records (usually just one file per trigger)
    for record in event['Records']:
        bucket_name = record['s3']['bucket']['name']

        # We unquote the key just in case the file name has spaces or special characters
        file_key = urllib.parse.unquote_plus(record['s3']['object']['key'], encoding='utf-8')

        print(f"📸 Activity detected! File: {file_key} uploaded to {bucket_name}")
        print('new update test')
        # Make it lowercase for easy checking
        file_extension = file_key.lower()

        if file_extension.endswith(('.jpg', '.jpeg')):
            print("Awesome! A JPEG file. Perfect for high-res wildlife photography.")
            # Put your JPEG processing logic here!

        elif file_extension.endswith('.png'):
            print("Cool, a PNG file. Nice lossless format, maybe a logo or vector art?")
            # Put your PNG processing logic here!

        else:
            print(f"File {file_key} is not a standard photo format we are tracking. Ignoring.")

    return {
        'statusCode': 200,
        'body': json.dumps('File processing completed successfully!')
    }