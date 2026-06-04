import json

def lambda_handler(event, context):
    print("Iniciando procesamiento de Thumbnail...")
    print("Evento recibido:", json.dumps(event))
    
    return {
        "type": "thumbnail",
        "status": "PROCESSED",
        "key": "outputs/thumbnails/thumb_image.jpg"
    }