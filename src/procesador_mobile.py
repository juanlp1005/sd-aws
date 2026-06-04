def lambda_handler(event, context):
    print("Iniciando optimización para dispositivos Móviles...")
    return {
        "type": "mobile",
        "status": "PROCESSED",
        "key": "outputs/mobile/mobile_image.jpg"
    }