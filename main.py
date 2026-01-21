import click
import json
import requests


def set_cookies(base_url: str, database_name: str, sap_account: str, sap_password: str) -> dict:

    # Disable the InsecureRequestWarning
    requests.packages.urllib3.disable_warnings()
    request_dict = {
        'CompanyDB': database_name,
        'UserName': sap_account,
        'Password': sap_password
    }
    response = requests.post(url=f'{base_url}/Login', data=json.dumps(request_dict), verify=False)

    cookies = ''
    response_dict = json.loads(response.text)
    try:
        b1_sessions = response_dict['SessionId']
        cookies = {'B1SESSION': b1_sessions}
    except Exception as e:
        status_code = response.status_code
        print(f'status_code={status_code}')
        print(f'response_dict={response_dict}')
        print(f'error={e}')
    return cookies



def set_baseurl(database_name: str) -> str:

    if 'TEST' in database_name or 'DEV' in database_name:
        base_url = 'https://tmsn-tsap2311.aadds.teamson.com:50000/b1s/v2'
    else:
        base_url = 'https://tmsn-sld2311.aadds.teamson.com:50000/b1s/v2'

    return base_url



@click.command()
@click.option(
    '-d', '--database', 'database_name',
    help='SAP database name',
    default='TW_TDC',
    show_default=True
)
@click.option(
    '-a', '--account', 'sap_account',
    help='SAP account',
    default='IT',
    show_default=True
)
@click.option(
    '-p', '--password', 'sap_password',
    help='SAP password',
    default='#Teamson88',
    show_default=True
)

def main(database_name: str, sap_account: str, sap_password: str):

    base_url = set_baseurl(database_name)
    cookies = set_cookies(base_url=base_url,
                          database_name=database_name,
                          sap_account=sap_account,
                          sap_password=sap_password)

    # get UDT
    response = requests.get(url=f"{base_url}/UserTablesMD('TRI_TRADE2')", cookies=cookies, verify=False)
    # /UserTablesMD('TRI_TRADE2')
    # /Orders

    try:
        response_dict = json.loads(response.text)
        # result_list = response_dict['value']

        print(json.presponse_dict)
        print(response_dict.get('TableName'))
        # for x in result_list:
        #     print(f'InternalKey={x["InternalKey"]}, UserCode={x["UserCode"]}, UserName={x["UserName"]}')
    except Exception as e:
        print(f'error={e}')




    #create UDF
    # base_fields = {}
    # base_fields.update({
    #     "Name": "BatchID",
    #     "Type": "db_Alpha",
    #     "Size": 50,
    #     "Description": "Batch ID",
    #     "SubType": "st_None",
    #     "LinkedTable": "",
    #     "DefaultValue": "",
    #     "TableName": "@TRI_TRADE22",
    #     "FieldID": 0,
    #     "EditSize": 50,
    #     "Mandatory": "tNO",
    #     "LinkedUDO": "",
    #     "LinkedSystemObject": "",
    #     "ValidValuesMD": []
    # })


    all_fields = [
        # {
        #     "Name": "BatchID",
        #     "Type": "db_Alpha",
        #     "Size": 50,
        #     "Description": "Batch ID",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 0,
        #     "EditSize": 50,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "Status",
        #     "Type": "db_Alpha",
        #     "Size": 20,
        #     "Description": "Process Status",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 1,
        #     "EditSize": 20,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": [
        #         {
        #             "Value": "0-Pending",
        #             "Description": ""
        #         },
        #         {
        #             "Value": "1-PO_Created",
        #             "Description": ""
        #         },
        #         {
        #             "Value": "2-SO_Created",
        #             "Description": ""
        #         },
        #         {
        #             "Value": "3-Completed",
        #             "Description": ""
        #         }
        #     ]
        # },
        # {
        #     "Name": "ErrorMsg",
        #     "Type": "db_Alpha",
        #     "Size": 254,
        #     "Description": "Error Message",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 2,
        #     "EditSize": 254,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "RetryCnt",
        #     "Type": "db_Numeric",
        #     "Size": 6,
        #     "Description": "Retry Count",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "0",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 3,
        #     "EditSize": 2,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {  # need link table
        #     "Name": "ItemCode",
        #     "Type": "db_Alpha",
        #     "Size": 30,
        #     "Description": "Item Code",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 4,
        #     "EditSize": 30,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },



        # {
        #     "Name": "Quantity",
        #     "Type": "db_Float",
        #     "Size": 16,
        #     "Description": "Quantity",
        #     "SubType": "st_Quantity",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 5,
        #     "EditSize": 16,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "SrcDB",
        #     "Type": "db_Alpha",
        #     "Size": 20,
        #     "Description": "Source DB",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 6,
        #     "EditSize": 20,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "TgtDB",
        #     "Type": "db_Alpha",
        #     "Size": 20,
        #     "Description": "Target DB",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 7,
        #     "EditSize": 20,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {  # need link bp code
        #     "Name": "S1_CardCode",
        #     "Type": "db_Alpha",
        #     "Size": 20,
        #     "Description": "Vendor Code",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 8,
        #     "EditSize": 20,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {
        #     "Name": "S1_DocDate",
        #     "Type": "db_Date",
        #     "Size": 8,
        #     "Description": "Date",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 9,
        #     "EditSize": 8,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_Remarks",
        #     "Type": "db_Alpha",
        #     "Size": 254,
        #     "Description": "Remarks",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 10,
        #     "EditSize": 254,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_ShipTo",
        #     "Type": "db_Alpha",
        #     "Size": 100,
        #     "Description": "ShipTo",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 11,
        #     "EditSize": 100,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_DelDate",
        #     "Type": "db_Date",
        #     "Size": 8,
        #     "Description": "Row Del.Date",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 12,
        #     "EditSize": 8,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_ImportLog",
        #     "Type": "db_Alpha",
        #     "Size": 50,
        #     "Description": "Row ImportLog",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 13,
        #     "EditSize": 50,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_FreeTxt",
        #     "Type": "db_Alpha",
        #     "Size": 50,
        #     "Description": "Row FreeText",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 14,
        #     "EditSize": 50,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_OriShipDate",
        #     "Type": "db_Date",
        #     "Size": 8,
        #     "Description": "Row Original ShipDate",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 15,
        #     "EditSize": 8,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_Purchsing_Entity",
        #     "Type": "db_Alpha",
        #     "Size": 50,
        #     "Description": "Row TMSN PurchasingEntity",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 16,
        #     "EditSize": 50,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_DocNum",
        #     "Type": "db_Numeric",
        #     "Size": 11,
        #     "Description": "Result DocNum",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 17,
        #     "EditSize": 10,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S1_DocEntry",
        #     "Type": "db_Numeric",
        #     "Size": 11,
        #     "Description": "Result DocEntry",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 18,
        #     "EditSize": 10,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {  # need linke bpcode
        #     "Name": "S2_CardCode",
        #     "Type": "db_Alpha",
        #     "Size": 20,
        #     "Description": "Customer Code",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 19,
        #     "EditSize": 20,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {
        #     "Name": "S2_RefNum",
        #     "Type": "db_Alpha",
        #     "Size": 100,
        #     "Description": "Cust Ref. No",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 20,
        #     "EditSize": 100,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S2_DocDate",
        #     "Type": "db_Date",
        #     "Size": 8,
        #     "Description": "Date",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 21,
        #     "EditSize": 8,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {
        #     "Name": "S2_WhsCode",
        #     "Type": "db_Alpha",
        #     "Size": 10,
        #     "Description": "Row Warehouse",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 22,
        #     "EditSize": 10,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },


        # {
        #     "Name": "S2_DelDate",
        #     "Type": "db_Date",
        #     "Size": 8,
        #     "Description": "Row Del.Date",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 23,
        #     "EditSize": 8,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        # {
        #     "Name": "S2_DocNum",
        #     "Type": "db_Numeric",
        #     "Size": 11,
        #     "Description": "Result DocNum",
        #     "SubType": "st_None",
        #     "LinkedTable": "",
        #     "DefaultValue": "",
        #     "TableName": "@TRI_TRADE2",
        #     "FieldID": 24,
        #     "EditSize": 10,
        #     "Mandatory": "tNO",
        #     "LinkedUDO": "",
        #     "LinkedSystemObject": "",
        #     "ValidValuesMD": []
        # },
        {
            "Name": "S3_CardCode",
            "Type": "db_Alpha",
            "Size": 15,
            "Description": "RBU Vendor Code",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 25,
            "EditSize": 15,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_DocDate",
            "Type": "db_Date",
            "Size": 8,
            "Description": "Date",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 26,
            "EditSize": 8,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_Remarks",
            "Type": "db_Alpha",
            "Size": 254,
            "Description": "Remarks",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 27,
            "EditSize": 254,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_WhsCode",
            "Type": "db_Alpha",
            "Size": 10,
            "Description": "RBU Row Warehouse",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 28,
            "EditSize": 10,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_DelDate",
            "Type": "db_Date",
            "Size": 8,
            "Description": "Row Del.Date",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 29,
            "EditSize": 8,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_ImportLog",
            "Type": "db_Alpha",
            "Size": 50,
            "Description": "Row ImportLog",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 30,
            "EditSize": 50,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_FreeTxt",
            "Type": "db_Alpha",
            "Size": 50,
            "Description": "Row FreeText",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 31,
            "EditSize": 50,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_OriShipDate",
            "Type": "db_Date",
            "Size": 8,
            "Description": "Row TMSN Original ShipDate",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 32,
            "EditSize": 8,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_Purchsing_Entity",
            "Type": "db_Alpha",
            "Size": 50,
            "Description": "Row TMSN PurchsingEntity",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 33,
            "EditSize": 50,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        },
        {
            "Name": "S3_DocNum",
            "Type": "db_Numeric",
            "Size": 11,
            "Description": "Result DocNum",
            "SubType": "st_None",
            "LinkedTable": "",
            "DefaultValue": "",
            "TableName": "@TRI_TRADE2",
            "FieldID": 34,
            "EditSize": 10,
            "Mandatory": "tNO",
            "LinkedUDO": "",
            "LinkedSystemObject": "",
            "ValidValuesMD": []
        }

    ]

    for e in all_fields:

        print("create element: ")
        print(e)

        try:
            response = requests.post(
                url=f"{base_url}/UserFieldsMD",
                cookies=cookies,
                verify=False,
                json=e
            )

            response_dict = json.loads(response.text)
            print(f"response:　{response_dict}")


        except Exception as e:
            print(f'error={e}')








if __name__ == '__main__':
    main()

