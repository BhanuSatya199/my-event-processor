import boto3
import os
import time
from consumer_logic import process_order_message, SomeTransientError

sqs = boto3.client(
    "sqs",
    endpoint_url=os.getenv("MESSAGE_BROKER_URL", "http://localhost:4566")
)

queue_url = os.getenv("SQS_QUEUE_URL", "http://localhost:4566/000000000000/my-queue")

while True:
    resp = sqs.receive_message(
        QueueUrl=queue_url,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=10
    )

    messages = resp.get("Messages", [])

    if messages:
        for msg in messages:
            try:
                process_order_message(msg["Body"])
                sqs.delete_message(
                    QueueUrl=queue_url,
                    ReceiptHandle=msg["ReceiptHandle"]
                )
            except SomeTransientError:
                print("Retry will be handled by SQS")
    else:
        time.sleep(2)
