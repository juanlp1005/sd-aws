def lambda_handler(event, context):
    print("Iniciando optimización para navegación Web...")
    return {
        "type": "web",
        "status": "PROCESSED",
        "key": "outputs/web/web_image.jpg"
    }