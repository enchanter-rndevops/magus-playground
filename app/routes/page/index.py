# app/routes/page/index.py

from fastapi import APIRouter, Request, Response

from app.config import settings
from app.templates import templates
from weasyprint import HTML
from pathlib import Path
import boto3
import uuid

from app.db import get_connection

router = APIRouter()

@router.get("/")
async def index(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="page/index.html",
        context={
            "settings": settings
        },
    )

@router.get("/test1.html")
async def test1(request: Request):

    with get_connection() as connection: 
        with connection.cursor() as cursor:
            sql = """
            SELECT now() as now
            """
            cursor.execute(sql)
            result =  cursor.fetchall()

    return templates.TemplateResponse(
        request=request,
        name="page/test1.html",
        context={
            "settings": settings,
            "result": result
        },
    )


# 
# JasperReportsはいろいろめんどくさいので、jinja2で帳票っぽいページを作成し、weasyprintでPDFに変換する方式にする。
# test2.html 
# このhtmlでページ本体を作成する。{% block content %} {% endblock %} で囲まれた部分が帳票の本体になる。
# cssが必要なら、{% block css %} {% endblock %} でcssを定義する。{% block css %} {% endblock %} は、report-base.htmlの<head>内に挿入される。
# このファイルは、htmlとなっているが、正確には先頭にある report-base.html 内にあるblock部分を定義しているものとなる。
# report-base.html にある block以外は無視されることに注意。
# 
# ページごとになにかするのは、JasperReportsでもけっこうめんどくさい。
# JasperReportsではページ区切りで何か行ったりすることができるらしいけど、
# jinja2では一行に表示するデータをforで回して表示するだけなので、ページ区切りで何かするのは難しい。
# 1ページに表示する行数を決めておき、forで回すときにページ区切りを入れるようにするのが簡単。
# あるいは、ページごとにforで回すデータを分割して、ページごとにforで回すようにするのもあり。
# 1ページごとに合計を出す場合は、ページごとに分割し、ページごとに合計を出すようにする方法がいいように思います。
# このサンプルではそのようになっていないので、ヘッダやフッタのみ表示されてしまう場合があります。
# cssでできることは意外と多いので、調べてみるといいでしょう。たとえば、偶数行、奇数行で背景色を変えるとか、ページごとにヘッダやフッタを表示するとか、いろいろできます。
# 
# これで Jaspersoft Studio とか使わなくてよくなる。WSLを使っていると、Jaspersoft Studioを使うのが面倒。Windowsのほうにインストールして \\wsl.localhost\ とかできるけど、どうにも不便。
# データソースを用意してアプリに組み込むのも面倒。
# さらに、テストを行う場合も、Jaspersoft Studioで帳票を作成して、アプリに組み込んで、テストするのは面倒。
# jinja2で帳票を作成する場合は、アプリの中で帳票を作成するので、テストもJUnitなどでCI/CDに組み込むこともできる。
# テスト対象はpdfではなく、生成されたhtmlをテストするだけでよい。
# 最終的な出力結果はpdfなので、最終的な出力が正しくなるかどうかを確認する必要があるが、これはCI/CDで自動化せずに、テンプレートファイル作成時に目視で確認するだけでもよい。

@router.get("/test2.html")
async def test2(request: Request):

    html = templates.get_template(
        "page/test2.html",
    ).render({
        "title": "帳票2",
        "items" : [
            {"name": "品1", "price": 100, "quantity": 1},
            {"name": "品2", "price": 210, "quantity": 2},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
            {"name": "品3", "price": 350, "quantity": 4},
        ],
        "total_price" : 99900,
        }
    )

    pdf = HTML(
            string=html,
            base_url=Path("app").resolve(),
            encoding="utf-8",
        ).write_pdf()

    # S3にアップロードする。
    # エンドポイントの設定などは、環境変数 
    # AWS_CONFIG_FILE, AWS_SHARED_CREDENTIALS_FILE
    # で設定する。
    # config.py で .env を読み込み、環境変数に設定している。
    # awse aws s3 ls s3://my-bucket/reports/
    # awse aws s3api get-object --bucket my-bucket --key reports/<uuidv4>.pdf report.pdf
    s3 = boto3.client(
        "s3",
    )

    uuidv4 = uuid.uuid4()
    s3.put_object(
        Bucket="my-bucket", # bucketはあらかじめ作成しておくこと。
        Key=f"reports/{uuidv4}.pdf",
        Body=pdf,
        ContentType="application/pdf"
    )

    return Response(
        content=pdf,
        media_type="application/pdf"
    )

@router.get("/test2a.html")
async def test2a(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="page/test2.html",
        context={
            "title": "帳票2",
            "items" : [
                {"name": "品1", "price": 100, "quantity": 1},
                {"name": "品2", "price": 210, "quantity": 2},
                {"name": "品3", "price": 350, "quantity": 4},
            ],
            "total_price" : 99900,
        },
    )


@router.get("/test3.html")
async def test3(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="page/test3.html",
        context={
            "title": "Test3",
        },
    )

