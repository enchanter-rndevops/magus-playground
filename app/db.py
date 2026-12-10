import os

import boto3
import pymysql

os.environ["LIBMYSQL_ENABLE_CLEARTEXT_PLUGIN"] = "1"

from app.config import settings

host = settings.db_host
port = settings.db_port
user = settings.db_user
password = settings.db_password
database = settings.db_name
region = settings.aws_region

connection = None

def get_connection():

    if(settings.db_iam_auth):
        rds = boto3.client("rds")
        token = rds.generate_db_auth_token(
            DBHostname=host,
            Port=port,
            DBUsername=user,
            Region=region,
        )
        connection = pymysql.connect(
            host=host,
            user=user,
            password=token,
            port=port,
            database=database,
            auth_plugin_map={
                "mysql_clear_password": None,
            },
            ssl_ca="./global-bundle.pem",
            ssl_verify_identity=True,
            ssl_verify_cert=True,
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection

    else:

        connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            port=port,
            database=database,
            cursorclass=pymysql.cursors.DictCursor
        )

        return connection
