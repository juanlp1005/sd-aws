import json
import boto3

s3_client = boto3.client('s3')

def lambda_handler(event, context):
    print("Evento recibido en Metadata:", json.dumps(event))
    
    # Si recibe una lista, significa que Step Functions unificó los resultados (Fan-In)
    if isinstance(event, list):
        print("Consolidando respuestas paralelas...")
        
        thumb_res = next(item for item in event if item.get('type') == 'thumbnail')
        web_res = next(item for item in event if item.get('type') == 'web')
        mobile_res = next(item for item in event if item.get('type') == 'mobile')
        meta_res = next(item for item in event if item.get('type') == 'metadata')
        
        # CORREGIDO: Nombre exacto de tu bucket actual
        mi_bucket = "bucket-procesamiento-juan" 
        image_id = "12345"
        
        json_final = {
            "imageId": image_id,
            "status": "COMPLETED",
            "thumbnail": f"s3://{mi_bucket}/{thumb_res['key']}",
            "web": f"s3://{mi_bucket}/{web_res['key']}",
            "mobile": f"s3://{mi_bucket}/{mobile_res['key']}",
            "metadata": {
                "width": meta_res['width'],
                "height": meta_res['height']
            }
        }
        
        # Guardar en S3
        s3_client.put_object(
            Bucket=mi_bucket,
            Key=f"outputs/{image_id}/report.json",
            Body=json.dumps(json_final, indent=4),
            ContentType='application/json'
        )
        return json_final

    # Si entra de forma individual en paralelo
    return {
        "type": "metadata",
        "status": "PROCESSED",
        "width": 1920,
        "height": 1080
    }