from ultralytics import YOLO

# Lista de modelos padrão do YOLOv8 (n, s, m, l, x)
model_versions = ["yolov8n.pt", "yolov8s.pt", "yolov8m.pt", "yolov8l.pt", "yolov8x.pt"]

print("=== Comparação de parâmetros das versões YOLOv8 ===\n")

for model_name in model_versions:
    # Carregar modelo
    model = YOLO(model_name)
    
    # Acesso ao modelo PyTorch puro
    pytorch_model = model.model
    
    # Total de parâmetros
    total_params = sum(p.numel() for p in pytorch_model.parameters())
    
    # Apenas parâmetros treináveis
    trainable_params = sum(p.numel() for p in pytorch_model.parameters() if p.requires_grad)
    
    print(f"{model_name}:")
    print(f"  Total de parâmetros: {total_params:,}")
    print(f"  Parâmetros treináveis: {trainable_params:,}\n")
