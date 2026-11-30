# Databricks notebook source
from databricks.sdk import WorkspaceClient
from databricks.sdk.core import Config

client = WorkspaceClient(config=Config())

resp = client.serving_endpoints.query(
    name="gte-large-en",
    input="Total Paid"
)

print(resp)
print(resp.data[0].embedding[:5])